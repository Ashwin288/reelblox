# ReelBlox · V3 story preset

A portable AI skill for planning and finishing 60-second Roblox stories. Pick a concept, get a timed shot list and use the included local exporter to combine an edited video, audio mix and word timestamps.

**Release 0.1.0** packages creative settings plus a Python finishing tool. Your AI client provides the model. Scene creation, animation, capture, speech generation, music and alignment require separate tools or supplied media. No account, server, paid API or studio access is required for the planning workflow.

## Quick start

1. [Download ReelBlox](https://github.com/Ashwin288/reelblox/archive/refs/heads/main.zip) and extract the entire ZIP. Install [Python 3.9 or newer](https://www.python.org/downloads/) if needed.
2. For Codex on Windows, double-click **Install-Windows.cmd**. On macOS or Linux run `python3 install.py` from the extracted folder. For Claude Code use `python3 install.py --target claude` or `py -3 install.py --target claude` on Windows.
3. Open a fresh session and try the prompt below.

> Use ReelBlox. Pitch five funny 60-second love stories set at the last train of the night. Give each a two-second hook and a visual twist. Wait for me to pick one.

After choosing, ask for a timed shot list and continuity sheet. See [the setup guide](SETUP.md) for Studio, export and troubleshooting. See [the sample episode](skills/reelblox/examples.md) for an example.

## Credits

Inspired by [playlikemen's Roblox Reels](https://github.com/playlikemen/roblox-reels-skill). This package contains independently written instructions and tools. It does not bundle the upstream skill, voice models, recordings or Roblox assets. Independent project, unaffiliated with Roblox.
