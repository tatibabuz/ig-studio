# ig-studio

Publish to Instagram and answer DMs and comments from Claude.

- `publish`: Reels, photo posts, carousels, Story preparation, removal, captions and weekly review.
- `inbox`: read and answer DMs and comments (from RIA Systems' instagram plugin).
- `configure`: connect or disconnect the Instagram connector (from the same plugin).

## Requirements

- An Instagram professional account (Business or Creator) for the connector.
- For publishing: a computer with Chrome open, Claude in Chrome connected, and the account signed in on instagram.com.

## First use

1. Connect the Instagram connector (ask "connect my Instagram").
2. Tell Claude your account name, content rules and usual posting time, or point it to your content calendar.
3. Attach a video or photos and say "post this on Instagram".

Nothing is published or sent without your approval.

## Risk

Publishing drives the instagram.com website with browser automation. Instagram's terms restrict
automated use, so your account could be warned or limited. Instagram can also change its interface
at any time. Use at your own risk. Not affiliated with Meta or Anthropic.

## Scheduling and platforms

Posts can be scheduled with Claude's scheduled tasks; the computer must be on and awake with Chrome connected. Windows and macOS with Chrome. Scheduling and macOS are not yet tested.

## Install

In claude.ai or the Claude desktop app: Customize > Plugins > Add > Add marketplace, enter `tatibabuz/ig-studio`, then add the `ig-studio` plugin and connect Instagram from its Connectors tab.

In Claude Code:

```
/plugin install ig-studio --marketplace tatibabuz/ig-studio
```
