---
name: reelblox
description: Plan, stage and finish vertical Roblox story reels, including recurring episodes, acting, cinematic shots, timed captions, audio direction and MP4 export. Use for ReelBlox and V3 short video requests.
---

# ReelBlox • V3

Read preset.json beside this file. Work in the user's project. Never put project assets or credentials inside the installed skill. Use explicit user choices over defaults.

## Story session
For a new story offer five short concepts with a two-second hook, conflict, escalation, twist and music cue. Wait for selection before rendering. When a script is already approved, go directly to staging. Save a continuity sheet for returning characters covering outfits, scale, voice labels, gestures and unresolved plot points. Preserve approved lines when possible. Time an actual spoken take before locking cuts. Compress setup if the payoff feels rushed.

Use preset beats as a starting point. Write a shot list with start/end, framing, on-screen action, dialogue, sound and the change the viewer should notice. Follow examples.md. Give each shot a purpose. Show the cause before the reaction. Plant an object early and reuse it in the reveal. Keep the last three seconds for the consequence. In comedy, cut the score ahead of the punchline and let a bystander react. In drama, hold on the listener after the admission.

## Staging
Check available tools. With a connected Roblox Studio client, identify the active place and use a dedicated ReelBlox scene folder in a working copy. Preserve unrelated objects. Build only original or authorized assets. Keep character scale, screen direction and key light consistent across cuts. Establish geography in a wide view, move to a two-shot for dialogue, then cut to an object insert or reaction. Keep the lower middle clear for captions. Use soft side lighting and readable silhouettes. Check casts and camera clipping from the final portrait framing.

Time each gesture to the recording. Let eyes lead the head, then shoulders. Give each hand a target and check contact at pickup and release. Stagger extras' reactions. Use quiet motion between lines. Check mouth closure during pauses. If capture is available, save a silent portrait cut to picture.mp4. If Studio or capture is unavailable, deliver the shot plan and state which inputs are missing. Never claim a render based on a plan alone.

## Sound and export
Use the supplied mix or a verified free speech provider the user configured. Avoid paid fallback. Keep voice labels consistent, audition two contrasting original voices for dialogue, preserve natural pitch and speed. Use authorized original music. Lower it under dialogue and leave room for effects. Save the finished mix as mix.wav. Use actual word alignment from the host or supplied timestamps for words.json. Never assume evenly spaced words are synchronized.

Run finish.py beside this skill with absolute project paths for picture, mix, words and output in that order. Use --no-captions only for footage that already has captions or if requested. Running the helper requires Python 3.9+, FFmpeg with libass and libx264, and FFprobe.

## Delivery
Watch the export with audio and once muted if tools allow. Check the first two seconds, prop visibility, subtitles on cuts, speaker changes, silent gaps and final hold. Rework failed shots before re-export. Report file path, verified duration, remaining issues and any checks skipped. Never upload or publish by default.
