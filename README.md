<p align="center">
  <img src="assets/hero.svg" alt="Frame Flow: More frames. Smoother motion." width="100%">
</p>

<p align="center">
  <a href="https://colab.research.google.com/github/eriner13/Frame-Flow/blob/main/Frame%20Flow.ipynb"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open in Colab"></a>
  <a href="https://github.com/eriner13/Frame-Flow/tree/v1.0.0-beta"><img src="assets/badges/version.svg" alt="Version 1.0.0 beta"></a>
  <a href="LICENSE"><img src="assets/badges/license.svg" alt="MIT License"></a>
  <a href="https://github.com/hzwer/Practical-RIFE"><img src="assets/badges/engine.svg" alt="RIFE 4.25"></a>
  <a href="COMPATIBILITY.md"><img src="assets/badges/tested.svg" alt="14 tested formats"></a>
</p>

<p align="center">
Frame interpolation in Google Colab, built for video editors. No local GPU setup required.<br>
<a href="#quick-start">Quick start</a> · <a href="#see-the-difference">Demo</a> · <a href="#compatibility">Compatibility</a> · <a href="#contributing">Contribute</a> · <a href="#privacy-and-credits">Credits</a>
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

<details>
<summary><strong>Step-by-step guide with screenshots (click to expand)</strong></summary>

The screenshots below come from a completed Frame Flow test in Google Colab. The mint outlines and numbered markers highlight the controls. The interface may look slightly different on your account.

### A. Select the GPU

From Colab's menu, choose **Runtime → Change runtime type**.

<p align="center"><img src="assets/guide/01-runtime.png" width="560" alt="Colab change runtime type dialog with T4 GPU and Save highlighted"></p>

1. Select **T4 GPU** under Hardware accelerator, if available.
2. Click **Save**. You don't need to upgrade to a paid plan to run Frame Flow on an available free T4.

### B. Run setup

<p align="center"><img src="assets/guide/02-setup.png" width="832" alt="Step 1 setup run button and successful model and GPU verification card"></p>

1. Click the play button beside **Step 1 · Set up Frame Flow**.
2. Wait until the card says **Ready to choose a video** and confirms the GPU test passed.

### C. Choose a video

<p align="center"><img src="assets/guide/03-upload.png" width="100%" alt="Step 2 source Upload selection, run cell button, and Choose files button after a successful upload"></p>

1. Select **Upload**; leave the Drive path blank and source color on **Auto**. For large files, you can optionally select Google Drive and supply the full video path.
2. Run **Step 2**.
3. Click **Choose files** when it appears, select your video and wait for the metadata card to show 100%. The button is disabled after the upload succeeds, as shown here.

### D. Choose frame rate and render

<p align="center"><img src="assets/guide/04-process.png" width="100%" alt="Step 3 target fps, bitrate, optional Preview first checkbox, and run button"></p>

1. Select a target frame rate higher than the source (60 FPS in this example).
2. Set bitrate; 30 Mbps is the default.
3. Optionally enable **Preview first** to watch a short side-by-side comparison before the full render. This is off by default. Leave **save_to_drive** unchecked for direct download.
4. Run **Step 3**. If you chose Preview first, click **Process full video** below the comparison when satisfied.

### E. Download and disconnect

<p align="center"><img src="assets/guide/05-download.png" width="100%" alt="Completed Video ready card at 100 percent and Step 4 download run button highlighted"></p>

1. Wait until the card says **Video ready** at 100%.
2. Run **Step 4** to download. Verify you have the saved output. If saving to Drive succeeded, it is in **My Drive → Frame Flow outputs**.

When you're finished, select **Runtime → Disconnect and delete runtime** to free the GPU. Disconnect only after saving or downloading the result.

</details>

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

## Contributing

Help improve Frame Flow through bug reports, reproducible compatibility tests, documentation, and focused fixes. AI-assisted contributions are welcome with transparent disclosure.

[Contribution guidelines](CONTRIBUTING.md) · [Testing guide](docs/TESTING.md) · [Open issues](https://github.com/eriner13/Frame-Flow/issues)

## Privacy and credits

No account keys or author personal paths are included. Uploaded videos are processed in your own Colab session. Google Drive is requested only when selected. Use footage you are authorized to process. Outputs preserve source metadata where supported, which can include titles, comments, GPS location or chapter data. Inspect or remove sensitive metadata before sharing exported video.

**Frame Flow** is created and maintained by [Erin (@eriner13)](https://github.com/eriner13). It wraps [Practical-RIFE](https://github.com/hzwer/Practical-RIFE), by Huang et al., and downloads the checksum-verified upstream model. See [third-party notices](THIRD_PARTY_NOTICES.md). It also uses PyTorch, FFmpeg and Colab.

## License

Frame Flow's original notebook and workflow are released under the [MIT License](LICENSE), Copyright (c) 2026 Erin (@eriner13). The upstream Practical-RIFE MIT notice is retained separately in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This project is independent of Google and the RIFE authors.

<p align="center"><sub>FRAME FLOW · Made for motion.</sub></p>
