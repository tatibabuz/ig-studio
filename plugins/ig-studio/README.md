# ig-studio

A Claude plugin for publishing to Instagram, reading your own insights and planning growth.

| Skill | What it does |
| --- | --- |
| `publish` | Reels, photo posts and carousels, captions and hashtags, scheduling, Story preparation, removal |
| `insights` | Reads your account and per-Reel numbers and reports what works |
| `edit` | Cuts dead air, adds a title and captions, normalises audio. The source file is kept |
| `growth` | Hooks, content ideas, experiments and profile advice based on your data |

## Requirements

- A computer with Chrome open and Claude in Chrome connected, signed in to your account on instagram.com.
- A professional account (Business or Creator) for insights.
- For `edit`: ffmpeg, Python 3 and Pillow where the video is.

No Instagram password, API key or connector is needed by the plugin.

## Install

In claude.ai or the Claude desktop app: Customize > Plugins > Add > Add marketplace, enter `tatibabuz/ig-studio`, then add the `ig-studio` plugin.

In Claude Code:

```
/plugin install ig-studio --marketplace tatibabuz/ig-studio
```

## First use

- "Post this video on Instagram" (attach it or connect its folder)
- "How did my last 10 Reels do?"
- "How can I get more followers?"

Nothing is published without your approval.

## Tested so far

Publishing and removing a Reel, and reading account and per-Reel insights. Carousel publishing was tried only up to the caption screen. Single photos, scheduling and macOS are not yet tested.

## Data

The plugin has no server and keeps no data of its own. In your browser, at your request, it reads your Instagram profile and insights and uploads your files and captions to instagram.com. A scheduled post keeps its file path and caption in the Claude scheduled task. Not intended for people under 18.

## Risk

The plugin operates the instagram.com website in your browser. Instagram's terms restrict automated use, so your account could be warned or limited. Instagram can also change its interface at any time. Use at your own risk. Not affiliated with Meta or Anthropic.
