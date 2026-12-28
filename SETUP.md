# ReelBlox setup guide

## Install the skill

Download and extract the complete archive. Open a terminal in the folder containing install.py. No pip packages are required.

| Destination | Windows | macOS or Linux |
|---|---|---|
| Codex | Double-click Install-Windows.cmd | `python3 install.py` |
| Claude Code | `py -3 install.py --target claude` | `python3 install.py --target claude` |
| Custom skills directory | `py -3 install.py --directory "C:\MySkills"` | `python3 install.py --directory ~/MySkills` |

Codex uses ~/.agents/skills/reelblox and the Claude option uses ~/.claude/skills/reelblox. Without Python, copy the entire skills/reelblox folder into your client's skills directory. Hosts accepting portable agent plugins can use the root plugin.json and skills folder together. In other clients, give the assistant SKILL.md, preset.json and examples.md as project context. A chat-only client can write plans but needs an external computer to run scripts.

Start a new session. Ask “Use reelblox and tell me the duration, caption color and final beat from preset.json.” Expect 60 seconds, yellow (#FFDE36) and a reaction from 57 to 60 seconds. If missing, check for a nested reelblox/reelblox folder and restart the client.

## Connect Roblox Studio if needed

1. Open a working copy of a place in Studio. Open Assistant Settings and select MCP Servers.
2. Enable Studio as an MCP server. Select Setup instructions. Copy the command and arguments shown by your installation into the AI client's custom STDIO MCP configuration. Add each argument separately. Restart the client and leave Studio open.
3. Ask the agent to report the active place and list the top-level Workspace objects without modifying them. Verify the place before allowing edits. If tools are unavailable, continue with a storyboard and capture manually.

ReelBlox is installed in the AI client. It adds no toolbar button to Studio. Review scene edits before saving. Keep keys in your provider's credential store and out of the project.

## Finish a reel

Install [FFmpeg and FFprobe](https://ffmpeg.org/download.html) on PATH with libx264 and libass support. Reopen the terminal. Run `ffmpeg -version` and `ffprobe -version`. Check `ffmpeg -filters` for the ass filter.

From the extracted package folder, prepare these local inputs.

- picture.mp4 — edited 60-second video. Use portrait 9:16 at 30 fps. Other shapes are center-cropped, and other frame rates are resampled.
- mix.wav — complete 60-second audio, including speech, effects and music. This replaces the camera audio. Use a provider or editor of your choice.
- words.json — time-aligned words in UTF-8. See [the format](skills/reelblox/examples.md). Use seconds, in order, without overlaps. Set break to true to start a fresh phrase after that word.

Run this command in Windows Terminal. Replace `py -3` with `python3` on macOS or Linux.

```sh
py -3 skills/reelblox/finish.py picture.mp4 mix.wav words.json episode.mp4
```

If captions are already on the picture, omit the JSON file.

```sh
py -3 skills/reelblox/finish.py picture.mp4 mix.wav episode.mp4 --no-captions
```

A successful export reports 1080 1920 1800 frames. Watch the result with sound, then muted. Inspect text placement, transitions, audio alignment and the final reaction. Use a new output name on each run.

## Troubleshooting and removal

- If Python is missing, install it from python.org and reopen the terminal.
- If the ass filter is missing, install an FFmpeg build with libass or use the no-captions option.
- If duration checks fail, adjust the picture and mix in your editor. The exporter refuses large timing mismatches.
- Edit the captions block in preset.json beside the copy of finish.py you run. The export resolution and frame rate are fixed in this release.
- To update, move the installed reelblox folder aside and rerun the installer. To uninstall, remove only the installed reelblox folder and restart the client. Keep your media in a separate project directory.
