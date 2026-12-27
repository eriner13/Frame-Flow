# Frame Flow

**Smoother video, without a local GPU.**

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/eriner13/Frame-Flow/blob/main/Frame%20Flow.ipynb)
![MIT License](https://img.shields.io/badge/license-MIT-blue) ![Public beta](https://img.shields.io/badge/version-1.0.0--beta-lightgrey)

Created and maintained by [Erin (@eriner13)](https://github.com/eriner13). Powered by Practical-RIFE.

Frame Flow is a self-contained Google Colab notebook that uses Practical-RIFE 4.25 to interpolate motion in SDR videos while retaining the original output dimensions. It is designed for editors who want a simpler workflow than setting up interpolation locally.

## Getting started

1. Click **Open In Colab** above, or download `Frame Flow.ipynb` and upload it at [Google Colab](https://colab.research.google.com/).
2. Save your own Colab copy if you want to retain your settings.
3. Choose **Runtime → Change runtime type → GPU**. Run step 1.
4. Choose a local upload or a Google Drive file. Run step 2.
5. Choose a higher frame rate and bitrate. Optionally enable Preview first. Run step 3.
6. Run step 4 to download the verified result; then disconnect the runtime.

Default: **60 fps, 30 Mbps, original dimensions**. The free Colab tier may offer a T4 GPU based on availability and usage limits; no GPU is guaranteed. No paid subscription is required by Frame Flow itself. For large files, use Drive if you have capacity and are comfortable granting its optional access.

## Features

- 48, 50, 59.94, 60 and 120 fps options; select a rate greater than the source.
- Side-by-side preview is optional and off by default. Enable Preview first to approve a five-second comparison before starting the full render.
- Automatic scene-cut detection and reduced-detail retry on GPU memory errors.
- 8-bit H.264 or 10-bit HEVC output; audio and supported subtitles copied or remuxed.
- Source color validation, original dimensions, output frame-count and audio timing checks.
- Local runtime outputs or optional Google Drive saving. If Drive saving fails, the verified local output remains downloadable; retry the save without re-rendering.

## Preview

![Frame Flow progress and completion cards](assets/dashboard.png)

Illustrative preview of the notebook dashboard. Rendering speed and estimates depend on your GPU and input.

## Compatibility

[View the tested format matrix](COMPATIBILITY.md): 14/14 combinations on Colab T4, including MP4, MOV, MKV, WebM, AVI and TS, multiple video and audio codecs, and Rec.709, Rec.601 and BT.2020 SDR.

The original 14-format T4 compatibility matrix passed; the release candidate also passed 26 local regression checks and a fresh free-T4 preview, render and download test. Real Google Drive authorization and failure recovery have not been tested end-to-end; the recovery path was tested with simulated failures. Long/4K runs and actual GPU memory exhaustion still need broader testing.

## Limitations

Progressive, square-pixel SDR input only. HDR, interlaced video, rotation metadata and unsupported pixel formats must be converted first. Missing or conflicting color tags may need an explicit SDR re-export. Variable-frame-rate sources are normalized. Interpolation is approximate, and difficult motion may produce artifacts. Output is re-encoded and is not lossless. Subtitle styling or fonts may change. Long renders can be interrupted by Colab runtime limits, and temporary files are lost at reset. Keep the source and download results before disconnecting.

## Privacy and credits

No account keys or author personal paths are included. Uploaded videos are processed in your own Colab session. Google Drive is requested only when selected. Use footage you are authorized to process. Outputs preserve source metadata where supported, which can include titles, comments, GPS location or chapter data. Inspect or remove sensitive metadata before sharing exported video.

Frame Flow wraps [Practical-RIFE](https://github.com/hzwer/Practical-RIFE), by Huang et al., and downloads the checksum-verified upstream model. See [third-party notices](THIRD_PARTY_NOTICES.md). It also uses PyTorch, FFmpeg and Colab.

## License

Frame Flow’s original notebook and workflow are released under the [MIT License](LICENSE), Copyright (c) 2026 Erin (@eriner13). The upstream Practical-RIFE MIT notice is retained separately in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This project is independent of Google and the RIFE authors.
