<p align="center">
  <img src="assets/hero.svg" alt="Frame Flow: More frames. Smoother motion." width="100%">
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/eriner13/Frame-Flow/blob/main/Frame%20Flow.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
  <a href="https://github.com/eriner13/Frame-Flow/tree/v1.0.0-beta"><img src="https://img.shields.io/badge/version-1.0.0--beta-44474b?style=flat-square" alt="Version 1.0.0 beta"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-44474b?style=flat-square" alt="MIT License"></a>
  <a href="https://github.com/hzwer/Practical-RIFE"><img src="https://img.shields.io/badge/engine-RIFE%204.25-5b876a?style=flat-square" alt="RIFE 4.25"></a>
  <a href="COMPATIBILITY.md"><img src="https://img.shields.io/badge/tested-14%2F14%20formats-5b876a?style=flat-square" alt="14 tested formats"></a>
</p>

<p align="center">
Frame interpolation in Google Colab, built for video editors. No local GPU setup required.<br>
<a href="#quick-start">Quick start</a> · <a href="#see-the-difference">Demo</a> · <a href="#compatibility">Compatibility</a> · <a href="#privacy-and-credits">Credits</a>
</p>

## See the difference

<p align="center">
  <img src="assets/motion-comparison.gif" width="684" alt="Actual 24 FPS input and 60 FPS Frame Flow output, presented side-by-side at half speed">
</p>

The same synthetic test clip before and after a real Frame Flow render on Colab's Tesla T4. Both sides play at half speed in this GIF to make the difference in motion easier to see; actual exported videos play at their normal duration. GIF colors are only for demonstration.

### Why Frame Flow?

- **Smoother motion:** RIFE 4.25 generates intermediate frames, with 48, 50, 59.94, 60 and 120 FPS choices.
- **Keep your original dimensions:** H.264/HEVC output, audio and supported subtitles carried over, source color and timing checks.
- **Simple cloud workflow:** Optional preview, live render metrics, automatic scene-cut detection and recovery from GPU memory errors.

## Quick start

1. [**Open Frame Flow in Google Colab**](https://colab.research.google.com/github/eriner13/Frame-Flow/blob/main/Frame%20Flow.ipynb). Save your own copy if desired.
2. Select **Runtime → Change runtime type → GPU**. Run **Step 1**.
3. Upload your video or choose a Google Drive file in **Step 2**.
4. Select a higher frame rate and bitrate in **Step 3**. Preview first is optional and off by default.
5. Run **Step 4** to download the verified result, then disconnect the runtime.

Default: **60 FPS · 30 Mbps · original dimensions.** Select a target rate higher than the source. The free Colab tier may offer a T4 depending on availability and usage limits; no GPU is guaranteed. No paid subscription is required by Frame Flow itself.

## A clean render dashboard

<p align="center">
  <img src="assets/dashboard.png" alt="Illustrative Frame Flow charcoal progress dashboard and video ready card" width="730">
</p>

See the current stage, percent, source → target FPS, processing speed, elapsed time and estimated time remaining. If optional Drive saving fails, the verified local output remains downloadable; you can retry the transfer without rerendering.

## Compatibility

[**View the tested format matrix →**](COMPATIBILITY.md)

The original 14-format T4 compatibility matrix passed, including MP4, MOV, MKV, WebM, AVI and TS; multiple video and audio codecs; and Rec.709, Rec.601 and BT.2020 SDR. The release candidate also passed 26 local regression checks and a fresh free-T4 preview, render and download test.

Real Google Drive authorization and failure recovery have not been tested end-to-end; the recovery path was tested with simulated failures. Long/4K runs and actual GPU memory exhaustion still need broader testing.

## Limitations

- Progressive, square-pixel SDR input only. HDR, interlaced video, rotation metadata and unsupported pixel formats must be converted first. Missing or conflicting color tags may need an explicit SDR re-export.
- Variable-frame-rate input is normalized. Interpolation is approximate, and difficult motion may produce artifacts. Output is re-encoded and is not lossless.
- Subtitle styling or fonts may change. Colab runtime limits can interrupt long renders; local temporary files are lost on reset.
- Keep the source and download results before disconnecting. For large files, use optional Drive if you have capacity and are comfortable granting its access.

## Privacy and credits

No account keys or author personal paths are included. Uploaded videos are processed in your own Colab session. Google Drive is requested only when selected. Use footage you are authorized to process. Outputs preserve source metadata where supported, which can include titles, comments, GPS location or chapter data. Inspect or remove sensitive metadata before sharing exported video.

**Frame Flow** is created and maintained by [Erin (@eriner13)](https://github.com/eriner13). It wraps [Practical-RIFE](https://github.com/hzwer/Practical-RIFE), by Huang et al., and downloads the checksum-verified upstream model. See [third-party notices](THIRD_PARTY_NOTICES.md). It also uses PyTorch, FFmpeg and Colab.

## License

Frame Flow's original notebook and workflow are released under the [MIT License](LICENSE), Copyright (c) 2026 Erin (@eriner13). The upstream Practical-RIFE MIT notice is retained separately in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This project is independent of Google and the RIFE authors.

<p align="center"><sub>FRAME FLOW · Made for motion.</sub></p>
