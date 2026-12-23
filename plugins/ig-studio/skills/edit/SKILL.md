---
name: edit
description: This skill should be used when the user asks to edit, trim, tighten or caption a short vertical video (Reel) before posting, remove dead air, add an on-screen title or subtitles, or fix quiet audio.
---

# Edit a Reel

Reply in the user's language. Work on a copy: never overwrite or delete the source video. Editing never publishes; posting is the `publish` skill and needs the user's approval.

## Needs

`ffmpeg`, `ffprobe`, Python 3 and Pillow, on the machine that holds the video (the connected computer's shell when available, otherwise the files are brought to the workspace and the result is written back).

## Steps

1. **Look first.** `ffprobe` for size and length. Make a contact sheet and view it:
   `ffmpeg -i in.mp4 -vf "fps=2,scale=240:-1,tile=5x4" -frames:v 1 sheet.jpg`
   Note visual glitches (face, hands, lips, objects) and tell the user. Editing cannot fix them.
2. **Find the speech.** `ffmpeg -i in.mp4 -af silencedetect=noise=-35dB:d=0.25 -f null -`. Very short bursts between silences are usually breaths, not words.
3. **Get the words.** Use the user's script. If a local speech-to-text tool is available, check the clip against it; if not, say the caption timing is estimated from pauses.
4. **Plan the cuts.** Start within 0.1 s of the first word, keep a short beat between lines, end soon after the last word. Where a cut would jump, give the next segment `"zoom": 1.08`.
5. **Write `spec.json`** (times are in the source video) and run `python3 scripts/reel_edit.py spec.json`:

```json
{"input": "in.mp4", "output": "out.mp4",
 "segments": [{"start": 0.5, "end": 2.2}, {"start": 3.5, "end": 6.1, "zoom": 1.08}],
 "title": "THE HOOK",
 "captions": [{"start": 0.6, "end": 2.0, "text": "FIRST LINE", "highlight": "LINE"}]}
```

Write title and captions already in the wanted case; automatic upper-casing breaks some alphabets.

6. **Check the result.** View a new contact sheet: text must not cover eyes or mouth, and must stay clear of the top and bottom edges where Instagram draws its own buttons. Listen or measure that audio is present (`volumedetect`).
7. Send the file to the user and wait for approval.

The script normalises loudness to about -14 LUFS. It needs a source with an audio track.
