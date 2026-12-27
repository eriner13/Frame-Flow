# Tested format compatibility

All **14 / 14** synthetic input combinations below completed a real RIFE render on a Google Colab Tesla T4 GPU in a fresh session on 27 December 2026. Every output passed the notebook's frame-count, resolution, bit-depth, timing and color-tag checks, and decoded with FFmpeg without errors.

| Input container | Video codec | Input bit depth | Audio codec | Input color | Output | Target fps |
| --- | --- | ---: | --- | --- | --- | ---: |
| MP4 | H.264 | 8 | AAC | Rec.709 limited | H.264 MP4 | 60 |
| MP4 | HEVC | 10 | E-AC-3 | Rec.709 limited | HEVC MP4 | 59.94 |
| MOV | ProRes 422 | 10 | PCM 24-bit | Rec.709 limited | HEVC MKV | 48 |
| MOV | DNxHR LB | 8 | PCM 16-bit | Rec.709 limited | H.264 MKV | 48 |
| MOV | H.264 | 8 | ALAC | Rec.709 limited | H.264 MP4 | 50 |
| WebM | VP9 | 8 | Opus | Rec.709 limited | H.264 MKV | 60 |
| MKV | AV1 | 8 | FLAC | Rec.709 limited | H.264 MKV | 48 |
| AVI | MPEG-4 Part 2 | 8 | MP3 | Known Rec.709 limited* | H.264 MP4 | 48 |
| TS | MPEG-2 | 8 | AC-3 | SMPTE 170M (Rec.601 NTSC) limited | H.264 MP4 | 48 |
| MKV | H.264 | 8 | DTS | Rec.709 limited | H.264 MKV | 48 |
| MP4 | H.264 | 8 | AAC | Rec.709 full | H.264 MP4 | 60 |
| MP4 | H.264 | 8 | AAC | SMPTE 170M (Rec.601 NTSC) limited | H.264 MP4 | 50 |
| MP4 | HEVC | 10 | AAC | BT.2020 SDR limited | HEVC MP4 | 48 |
| MP4 | H.264 | 8 | AAC | Known Rec.709 limited* | H.264 MP4 | 120 |

*The AVI and untagged MP4 did not provide complete color information; the explicit Known Rec.709 limited override was used only for these known synthetic sources. For real inputs, select an override only if you are sure of the source color settings. Outputs may switch to MKV so additional audio codecs and supported subtitles can be retained rather than converted or discarded.

Additional GPU tests: 10-bit HEVC MKV with two FLAC audio tracks and an SRT subtitle; an abrupt scene cut at 24→48 fps; and the actual Colab preview, process and download interface with a 3-second 24→60 fps synthetic clip. That clip's audio payload was bit-for-bit identical to the source and the downloaded output had 180 frames, exactly 3 seconds, and unchanged dimensions and color tags.

These are focused test cases, not guarantees for every possible codec profile or long video. HDR PQ/HLG, ambiguous wide-gamut tags, interlacing, non-square pixels, rotation metadata, odd frame dimensions and unsupported pixel formats are explicitly rejected. Re-export problematic footage as explicitly tagged progressive SDR before using the notebook. Colab free GPU availability and session limits vary. Long/full-length and 4K performance, Drive save/mount, and actual OOM retry remain unverified in this release test.
