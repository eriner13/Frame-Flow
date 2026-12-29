# Contributing to Frame Flow

Thanks for helping improve Frame Flow. The goal is a reliable, approachable frame-interpolation workflow for video editors using Google Colab. Bug reports, reproducible test results, documentation improvements and focused code changes are all welcome.

## Getting started

1. Read the [README](README.md) and [tested compatibility matrix](COMPATIBILITY.md), including the limitations. Check [open issues](https://github.com/eriner13/Frame-Flow/issues) for existing work.
2. For an existing issue, leave a short comment before starting a fix so we can avoid duplicate work. If you have a larger feature in mind, open an issue to discuss the scope first.
3. Fork the repository, create a branch from its current `main`, and keep each pull request focused on one problem. Use your own copy of the notebook in Colab, not the released notebook.
4. Follow the [testing guide](docs/TESTING.md). Report both successes and failures, and distinguish a test that was not run from one that passed. Documentation-only changes do not require a GPU run.

Frame Flow is a beta. No paid Colab plan or hardware purchase is required to contribute. Free GPU availability varies; if you cannot obtain a suitable runtime, a useful CPU-only test, documentation improvement or carefully described partial result is welcome.

## Testing and quality

- For notebook changes, check that the notebook is valid JSON, contains no unexpected saved cell outputs or personal paths, and opens in Colab. For runtime or processing changes, run a small synthetic clip through setup, input, processing and download when a compatible GPU is available.
- Preserve the supported input contract, original output dimensions, target timing, audio/subtitle handling, source color checks, scene-cut behavior and verified-output checks unless the issue explicitly proposes changing them.
- Add a focused regression case for behavior changes, using synthetic or appropriately licensed fixtures and reproducible commands. Never commit large media, model weights, personal footage or generated video outputs.
- Record the exact commit, environment, settings, commands, results and limitations. Do not report a simulated GPU failure as a real GPU test.
- Keep dependencies and model downloads pinned/verified; explain any changes to them and update [third-party notices](THIRD_PARTY_NOTICES.md) when needed. Do not introduce paid services or extra credentials as a requirement.

See the [testing guide](docs/TESTING.md) for suggested input generation and output verification commands.

## AI-assisted contributions

AI-written and AI-assisted contributions are welcome, including implementation, tests, documentation and review. Disclose the agent/model assistance in your issue report or pull request and explain the change, why it is needed and how it was verified. Submit work you understand and are prepared to maintain or discuss. Never invent test results, authorship or evidence; reviewers may request a reproducer or further checks.

## Reporting issues and opening pull requests

Use the bug-report or compatibility/testing template when appropriate. Include exact reproduction steps, expected and actual behavior and sanitized error output. Do not post private footage, Google Drive paths containing personal information, account details, access tokens, private metadata or sign-in information. For security-sensitive findings, use GitHub's private vulnerability reporting if available; otherwise request a private reporting channel without posting exploitable details.

Pull requests should link the relevant issue, describe the change, include evidence and note anything not tested. Maintainers review the change and its results before merging; submitting a pull request does not guarantee acceptance. Keep discussion respectful and constructive.

By contributing, you agree that your original contribution is made available under the project's [MIT License](LICENSE). Retain applicable upstream copyright and license notices.
