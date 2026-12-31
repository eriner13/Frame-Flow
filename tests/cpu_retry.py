"""Offline CPU simulation for the retry and download controls in Frame Flow.

Run as a script in a disposable environment with the clip in docs/TESTING.md.
The notebook's installation, cloud services, model and GPU are never started.
"""

import ast
import hashlib
import json
import os
import queue
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
import types
import uuid
from fractions import Fraction
from pathlib import Path
from unittest.mock import MagicMock, patch

if __name__ != "__main__":
    raise RuntimeError("Run the harness as a standalone script")
if not __debug__ or os.environ.get("PYTHONOPTIMIZE"):
    sys.exit("This test requires Python assertions")
if len(sys.argv) != 2:
    sys.exit("Usage: python tests/cpu_retry.py frameflow-test-1080p.mp4")
INPUT = Path(sys.argv[1]).resolve(strict=True)
NB = Path(__file__).resolve().parents[1] / "Frame Flow.ipynb"
source = NB.read_text(encoding="utf-8")
# The engine and UI cells below are executable code. Review changes before
# updating the digest. Use the exact text that passed this check.
if (
    hashlib.sha256(source.encode()).hexdigest()
    != "e438ddeca882b1100964f27376cb1392669abc2bb0a67a053d1c66a712d597b2"
):
    sys.exit("Notebook changed. Review the cells before running this test.")
step1, _, step3, step4 = [
    "".join(c["source"])
    for c in json.loads(source)["cells"]
    if c["cell_type"] == "code"
]
body = ast.parse(step1)
(engine,) = [
    n.args[0].value
    for n in ast.walk(body)
    if isinstance(n, ast.Call)
    and isinstance(n.func, ast.Attribute)
    and isinstance(n.func.value, ast.Name)
    and n.func.value.id == "ENGINE"
    and n.func.attr == "write_text"
]
assert engine.startswith("import argparse")
assert "def verify(" in engine and "sys.exit(42)" in engine
# Load the original verifier without invoking the engine entry point.
ff = types.ModuleType("ff")
exec(compile(engine, "engine.py", "exec"), ff.__dict__)
for f in body.body:
    if isinstance(f, ast.FunctionDef) and f.name in ("clock", "size", "err"):
        exec(compile(ast.Module(body=[f], type_ignores=[]), "helpers.py", "exec"))

MODE = "auto"
INFO = ff.inspect_source(INPUT, MODE)
print("CPU simulation, no CUDA, no RIFE, no real Colab or Drive", flush=True)
print(
    sys.version.split()[0],
    subprocess.check_output(["ffmpeg", "-version"], text=True).splitlines()[0],
)
# The regular engine's exception-to-status mapping stays in place. Override only
# the model pipeline, leaving the actual watcher and file checks active.
mock = r"""
def main():
    def arg(key):
        return sys.argv[sys.argv.index("--" + key) + 1]

    source, dest = Path(arg("input")), Path(arg("output"))
    trace = Path("attempts.jsonl")
    i = len(trace.read_text().splitlines()) if trace.exists() else 0
    next_status = json.loads(Path("plan.json").read_text())[i]
    leftovers = sorted(f.name for f in dest.parent.iterdir())
    with trace.open("a") as log:
        print(
            json.dumps(
                [
                    float(arg("scale")),
                    "--no-bars" in sys.argv,
                    next_status,
                    leftovers,
                    str(dest.parent),
                ]
            ),
            file=log,
        )
    assert not leftovers
    report("Preparing video")
    if next_status in [42, 43]:
        dest.write_bytes(b"incomplete render")
        (dest.parent / "frames.tmp").write_bytes(b"sentinel")
        (dest.parent / "attempt.log").write_text("simulated-partial\n")
        if next_status == 43:
            raise ValueError("Changing borders detected")
        raise RuntimeError("simulated out of memory")
    fps = Fraction(arg("fps"))
    info = inspect_source(source, arg("source-color"))
    count = schedule(240, Fraction(info["rate"]), fps)
    if next_status == "bad-fps":
        import shutil

        shutil.copyfile(source, dest)
    else:
        assert next_status == 0
        # CPU cadence conversion, no interpolation model or image quality claims.
        subprocess.run(
            [
                "ffmpeg",
                "-v",
                "error",
                "-nostdin",
                "-threads",
                "2",
                "-i",
                str(source),
                "-map",
                "0:v:0",
                "-map",
                "0:a:0",
                "-vf",
                "fps=" + str(fps),
                "-c:v",
                "libx264",
                "-threads",
                "2",
                "-preset",
                "ultrafast",
                "-b:v",
                arg("mbps") + "M",
                "-pix_fmt",
                "yuv420p",
                "-colorspace",
                "bt709",
                "-color_primaries",
                "bt709",
                "-color_trc",
                "bt709",
                "-color_range",
                "tv",
                "-movflags",
                "+write_colr",
                "-c:a",
                "copy",
                str(dest),
            ],
            check=True,
        )
    report("Verifying frames, color and audio timing")
    verify(source, dest, info, count, fps)
    report("Checked", frames=count, total=count, cuts=0, border=0)
"""
assert engine.count("if __name__=='__main__':") == 1
test_engine = engine.replace(
    "if __name__=='__main__':", mock + "\nif __name__=='__main__':"
)


def independent(file, fps, frames):
    streams = json.loads(
        subprocess.check_output(
            [
                "ffprobe",
                "-v",
                "error",
                "-count_frames",
                "-show_streams",
                "-show_format",
                "-of",
                "json",
                str(file),
            ]
        )
    )["streams"]
    video, audio = streams
    assert (video["width"], video["height"], video["codec_name"], video["pix_fmt"]) == (
        1920,
        1080,
        "h264",
        "yuv420p",
    )
    assert (
        Fraction(video["avg_frame_rate"]) == fps
        and int(video["nb_read_frames"]) == frames
    )
    assert all(
        video[k] == "bt709"
        for k in ["color_primaries", "color_space", "color_transfer"]
    )
    assert video["color_range"] == "tv"
    assert audio["codec_name"] == "aac" and audio["sample_rate"] == "48000"
    assert all(abs(float(track["duration"]) - 10) < 0.03 for track in streams)
    subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-v",
            "error",
            "-xerror",
            "-threads",
            "2",
            "-i",
            str(file),
            "-map",
            "0:v:0",
            "-map",
            "0:a?",
            "-f",
            "null",
            "-",
        ],
        check=True,
    )
    print(
        "Independent decode OK",
        fps,
        "fps",
        frames,
        "frames 1920x1080 h264 yuv420p bt709 tv",
        video["duration"],
        "s AAC 48kHz",
        audio["duration"],
        "s",
        flush=True,
    )


GPU = "CPU simulation"
selection_id = 1
READY = True
save_to_drive = False
widgets = MagicMock()
display = MagicMock()


def card(title, detail="", *args, **kwargs):
    return title, detail


class Panel:
    def __init__(self, item, **kwargs):
        self.update(item)

    def update(self, item):
        panels.append(item)


class ObservedWorker(subprocess.Popen):
    def wait(self, *args, **kwargs):
        status = super().wait(*args, **kwargs)
        worker_status[self.pid] = status
        return status


independent(INPUT, 24, 240)
with tempfile.TemporaryDirectory() as root:
    root = Path(root)
    first_success = None
    for num, (plan, expected, expect_error) in enumerate(
        [
            ([42, 0], [1, 0.5], None),
            ([42, 42, 0], [1, 0.5, 0.25], None),
            ([42, 42, 42], [1, 0.5, 0.25], "GPU memory exhausted"),
            ([42, 43, 42, 42], [1, 0.5, 0.5, 0.25], "GPU memory exhausted"),
            ([42, "bad-fps"], [1, 0.5], "Frame rate check failed"),
        ]
    ):
        BASE = root / str(num)
        BASE.mkdir()
        LOG = BASE / "diagnostics.txt"
        MODEL = BASE / "unused"
        ENGINE = BASE / "mock.py"
        ENGINE.write_text(test_engine)
        (BASE / "plan.json").write_text(json.dumps(plan))
        panels = []
        files = MagicMock()
        widgets.reset_mock()
        # Leave the earlier verified video present to test stale OUTPUT clearing.
        OUTPUT = first_success
        start = time.monotonic()
        worker_status = {}
        with patch.object(subprocess, "Popen", ObservedWorker):
            exec(compile(step3, "step3.py", "exec"))
        elapsed = time.monotonic() - start
        rows = [
            json.loads(line)
            for line in (BASE / "attempts.jsonl").read_text().splitlines()
        ]
        print(
            "Plan",
            plan,
            "scales",
            [x[0] for x in rows],
            "no-bars",
            [x[1] for x in rows],
            "seconds",
            round(elapsed, 2),
            "last panel",
            panels[-1][0],
            flush=True,
        )
        print("Observed process exits", list(worker_status.values()))
        assert list(worker_status.values()) == [
            1 if x == "bad-fps" else x for x in plan
        ]
        assert [x[0] for x in rows] == expected
        assert [x[1] for x in rows] == [43 in plan[:i] for i in range(len(plan))]
        assert all(not r[3] and not Path(r[4]).exists() for r in rows)
        assert all(panels[i][0] for i in range(len(panels)))
        started = [
            x for x in LOG.read_text().splitlines() if x.startswith("FRAMEFLOW ")
        ]
        stages = [json.loads(x[10:])["stage"] for x in started]
        assert stages.count("Memory limit") == plan.count(42)
        assert stages.count("Preparing video") == len(plan)
        print("Worker events", stages, "clean folders", len(rows))
        exec(compile(step4, "step4.py", "exec"))
        if expect_error:
            assert OUTPUT is None
            assert not list((BASE / "outputs").iterdir())
            assert first_success.is_file()
            files.download.assert_not_called()
            assert expect_error in panels[-1][1], panels[-1][1]
            assert "Checked" not in stages
            print(
                "Expected failure", expect_error, "Step 4 download calls=0", flush=True
            )
            if plan == [42, 42, 42]:
                assert widgets.Button.call_args.kwargs["description"] == "Retry"
                (retry,) = widgets.Button.return_value.on_click.call_args.args
                (BASE / "plan.json").write_text(json.dumps(plan + [42, 0]))
                worker_status = {}
                start = time.monotonic()
                with patch.object(subprocess, "Popen", ObservedWorker):
                    retry(None)
                elapsed = time.monotonic() - start
                retried = [
                    json.loads(line)
                    for line in (BASE / "attempts.jsonl").read_text().splitlines()
                ][3:]
                assert widgets.Button.return_value.disabled
                assert [x[0] for x in retried] == [1.0, 0.5]
                assert list(worker_status.values()) == [42, 0]
                assert all(not x[3] and not Path(x[4]).exists() for x in retried)
                assert rows[-1][4] != retried[0][4]
                assert panels[-1][0] == "Video ready"
                assert (
                    OUTPUT
                    and OUTPUT != first_success
                    and OUTPUT.is_file()
                    and first_success.is_file()
                )
                exec(compile(step4, "step4.py", "exec"))
                files.download.assert_called_once_with(str(OUTPUT))
                print(
                    "Manual Retry exits",
                    list(worker_status.values()),
                    "scales",
                    [x[0] for x in retried],
                    "seconds",
                    round(elapsed, 2),
                    "new directory, no leftovers, exactly one new download",
                    flush=True,
                )
                independent(OUTPUT, 60, 600)
        else:
            assert OUTPUT and OUTPUT.is_file() and stages[-1] == "Checked"
            assert panels[-1][0] == "Video ready"
            files.download.assert_called_once_with(str(OUTPUT))
            copy = BASE / "retrieved.mp4"
            shutil.copyfile(OUTPUT, copy)
            assert copy.stat().st_size == OUTPUT.stat().st_size
            independent(copy, 60, 600)
            if first_success is None:
                first_success = OUTPUT
print(
    "PASS: 5 simulated sequences plus manual Retry, 3 verified outputs and 3 guarded failures."
)
