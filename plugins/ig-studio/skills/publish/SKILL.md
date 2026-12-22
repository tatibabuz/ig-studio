---
name: publish
description: This skill should be used when the user asks to publish, post, repost or remove an Instagram Reel, photo, carousel or Story, schedule a post, or asks for captions, hashtags, a content calendar or a performance review for their Instagram account.
---

# Publish to Instagram

Reply in the user's language. This skill publishes through the instagram.com website in the user's own Chrome. It extends the `inbox` skill; the connector cannot publish or delete. Say something was published or removed only after checking the profile or `list_recent_posts`.

## What works

| Type | State |
| --- | --- |
| Reel | Tested end to end: published, verified, deleted |
| Carousel | Tested with 2 photos up to the caption screen, not shared |
| Single photo | Same dialog, not tested separately |
| Story | No option to add one seen on desktop instagram.com; the user posts it from a phone |

## The user's settings

Take the account name, content rules, language, posting time and calendar from the conversation or the user's files. Ask only for what the current task needs. Never assume an account: confirm that the one signed in to Chrome is the one the user means.

The connector's `list_recent_posts` gives no view counts. For performance, read the profile's Reels tab or ask for an insights screenshot.

## Content

- Write captions in the audience's language, in the user's voice.
- At most 5 hashtags, specific to the topic. They help search more than reach.
- Ask the user to watch the final version before it goes out.
- For realistic AI-generated or AI-altered media, turn on Instagram's AI label.
- Follow Instagram's rules; do not post content the user has no right to use.

## Before any post

1. Check `list_recent_posts` so the same content is not posted twice.
2. Open the file and check the picture and on-screen text.
3. `file_upload` accepts 3.8 MB per call in total. Re-encode a larger video in two passes, choosing the bitrate so the result lands near 3.4 MB (about 27000 / duration in seconds, in kbit/s, audio included):
   `ffmpeg -y -i in.mp4 -c:v libx264 -preset slow -b:v <rate>k -pix_fmt yuv420p -pass 1 -an -f null /dev/null && ffmpeg -y -i in.mp4 -c:v libx264 -preset slow -b:v <rate>k -pix_fmt yuv420p -pass 2 -c:a copy -movflags +faststart out.mp4`
   Compare a few frames with the original and tell the user if quality drops visibly. Convert photos to JPG.
4. Show the file, caption, hashtags, time and account, and get an explicit yes.

If Instagram shows a warning, a verification check or a block, stop and tell the user.

Button names below are in English; match them by meaning when the interface uses another language.

## Reel

1. Profile, Create, Post. Upload through the hidden file input with `file_upload`.
2. Wait until the video has loaded; clicks before that are lost.
3. Crop button, Original (the default is square).
4. Next, Next.
5. Enter the caption and hashtags.
6. If the media needs it, turn ON the "Add AI label" switch (off by default).
7. Share and wait up to about a minute.
8. Verify with `list_recent_posts`, give the link, close the tabs opened.

## Photo and carousel

1. Upload as above; for a carousel, send all files in one call in display order.
2. On the crop screen choose Original or 4:5 and arrow through every slide.
3. Next (edit), Next (caption).
4. Caption, hashtags, AI label if needed, Share, verify.

## Story

Do not publish from desktop. Prepare the 9:16 file and the overlay text and hand them to the user to post from a phone.

## Scheduled post

Use Claude's scheduled tasks, not the operating system's scheduler. Not yet tested end to end; say so the first time.

At scheduling time:
1. Confirm the date, time and time zone.
2. Show the exact file, caption, hashtags and account, and get an explicit yes.
3. Make sure the run can reach the file: a new session has no chat attachments, so keep the final file in a folder connected on the user's computer, or set a one-off reminder back into the current conversation.
4. Create a one-off task that requires the user's computer. Write into it the file path and size, the caption and hashtags word for word, the account, the time, and that the user approved them.
5. Tell the user the computer must be on, awake, with Chrome open and connected, and whether the task may pause to ask for approval.

At run time:
1. Check that the file is unchanged, the right account is signed in and the content has not already been posted.
2. Publish exactly what was approved, then verify and report.
3. Do not publish if anything differs, or if the run is more than 30 minutes late; tell the user instead.

If no scheduling tool is available, say so and suggest scheduling in the Instagram mobile app (professional accounts).

## Platforms

Works with Chrome on Windows and macOS. Not yet tested on macOS. Keep the computer from sleeping at the scheduled time. Run ffmpeg where Claude runs commands; if that is the user's Mac and ffmpeg is missing, ask before installing it (for example with `brew install ffmpeg`). On Windows without a Unix shell, use `NUL` in place of `/dev/null`.

## Dry run

Go as far as the caption screen, close the dialog, discard the draft, and check the post count is unchanged.

## Remove a post

Only on the user's request. Confirm which link, open it, menu, Delete, confirm. Check that only that post is gone. It stays recoverable in "Recently deleted" for 30 days.

## Weekly review

Collect views, compare by topic and hook, do more of what holds and replace what does not. Draw no firm conclusion from little data.
