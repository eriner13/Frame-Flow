# Testing Frame Flow

The published [compatibility report](../COMPATIBILITY.md) records the tests actually performed on the beta. It is not a guarantee for every profile, GPU or video duration.

## Reproduce with synthetic media

Use a clean Colab GPU runtime when available, and open a copy of the notebook at the exact commit or tag you intend to test. Record the runtime/GPU type, PyTorch and FFmpeg versions, notebook revision, and source and target settings. Run Steps 1–4 in order. Use a small input first, and stop rather than trying to bypass Colab's normal resource limits.

With FFmpeg installed (locally or in Colab), this command creates a 10-second 1080p, 24 FPS, progressive, square-pixel Rec.709 SDR H.264 test clip with a synthetic audio tone. It contains no third-party footage.

```sh
ffmpeg -hide_banner -f lavfi -i testsrc2=size=1920x1080:rate=24 -f lavfi -i sine=frequency=1000:sample_rate=48000 -t 10 -vf setsar=1 -c:v libx264 -preset ultrafast -crf 23 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -x264-params colorprim=bt709:transfer=bt709:colormatrix=bt709 -movflags +write_colr -c:a aac -b:a 128k -shortest frameflow-test-1080p.mp4
```

For a short 4K UHD test, change `1920x1080` to `3840x2160`, change `-t 10` to `-t 3`, and use a different output filename. For a longer 1080p test, begin with a 60-second clip and increase duration only if time, disk space and runtime quota permit. Do not overwrite your original clips. For the initial test, choose Auto source color, 60 FPS and the default 30 Mbps output bitrate; leave preview off for a full render.

## Verify the output

Record the notebook's final verification result and download the completed file before disconnecting. An independent metadata and decode check is useful:

```sh
ffprobe -v error -show_streams -show_format -of json frameflow-test-1080p.mp4
ffprobe -v error -count_frames -show_streams -show_format -of json OUTPUT_FILE.mp4
ffmpeg -hide_banner -v error -xerror -i OUTPUT_FILE.mp4 -map 0:v:0 -map '0:a?' -f null -
```

Replace `OUTPUT_FILE.mp4` with the actual output name and extension. The first command checks the input; the second counts decoded output frames (it may take time); the third checks decode integrity of video and any audio. Verify:

- The render completes and passes the notebook's final checks. Output width and height match the input, and output FPS matches the target.
- For a constant-rate input with N frames and rate S, expected output frame count is ceil(N × target FPS / S); for the 240-frame, 24→60 FPS example this is 600 frames. The playback duration should remain constant within frame rounding.
- Audio streams, timing and supported subtitles are preserved as documented. The notebook checks audio start/end offsets within 100 ms; this is not proof of perfect lip sync for every scene. Record any observable drift.
- SDR color tags and expected output bit depth are retained, and the output decodes without errors. Visual interpolation quality and artifacts are separate observations from format validity.

Report the input duration and decoded frame count, target FPS, actual output FPS/frames, resolution, container/codecs, color information, audio tracks, processing time, result and any error. Include memory or disk measurements only if actually measured, and say how they were measured. GPU/runtime interruptions should be recorded as such, not automatically called product bugs.

## Memory recovery

Step 3 launches the interpolation engine in a subprocess. On a reported out-of-memory error (exit status 42), it restarts from the beginning at reduced inference scales: 1, 0.5, then 0.25. Output dimensions remain the original resolution; interpolation detail can change. A further memory error at 0.25 produces a readable terminal error and no verified output.

For a CPU-only or simulated test, use a separate local notebook copy and substitute a controlled mock for the processing subprocess. Report the simulated exit statuses and observed scale/retry behavior; do not commit the mock as a production bypass. For real-runtime evidence, record a CUDA memory error if it occurs during a reasonable supported clip render, the attempted scales, whether recovery succeeded, and whether Step 4 downloaded only a verified result. Do not deliberately exhaust an entire runtime or use paid resources to force this case. A run that never encounters OOM is useful compatibility evidence, not a successful real OOM recovery test.

## Offline CPU check of the retry flow

On Linux, create the 10-second 1080p synthetic clip above. From the repository
root, run the following in a disposable environment with Python 3.11, FFmpeg
and ffprobe. Run only against a trusted checkout. The script executes code
from the notebook and checks its revision before doing so.

```sh
python tests/cpu_retry.py frameflow-test-1080p.mp4
```

The script substitutes a CPU worker for model inference. It exercises the
notebook's actual retry loop, cleanup, verification and download guard.
It checks repeated memory errors, a border retry, a wrong frame rate and
manual Retry after exhaustion. Each success must decode with 600 video
frames at 60 fps and the audio intact. The harness uses temporary outputs
and simulated UI and download calls. It does not test CUDA allocation,
interpolation quality, Colab or Drive. Keep the real GPU check above.

## Before submitting changes

For a local notebook JSON check, run:

```sh
python -m json.tool "Frame Flow.ipynb" > /dev/null
```

On Windows Command Prompt, use `> NUL` instead. Clear all saved outputs and personal paths before committing changes. Test the changed behavior, and specify which checks were not run. Keep test artifacts outside the repository unless a tiny, licensed synthetic fixture is needed and approved.

See [CONTRIBUTING.md](../CONTRIBUTING.md) for the contribution and AI disclosure policy.
