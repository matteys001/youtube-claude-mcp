# CreatorOS – YouTube Creator Intelligence (Claude plugin)

Ask Claude how your YouTube channel is really doing. This plugin adds the **youtube-channel-review** skill, which turns
your YouTube Studio analytics export into clear, evidence-based answers: which stage holds each video back (discovery,
click, retention or subscriber conversion), which videos to replicate, when your uploads tend to do best, and three
concrete actions for the week.

## How to use it

1. In **YouTube Studio → Analytics → Advanced mode**, open the **Content** tab and pick a period.
2. Optional: add **Impressions**, **Impressions click-through rate (%)**, **Average percentage viewed (%)** and **Subscribers**.
3. Click **Export → Comma-separated values (.csv)**, unzip, and upload **Table data.csv** to Claude.
4. Ask, for example: *"How is my channel doing and what should I fix this week?"* or *"When should I publish my Shorts?"*

Every answer labels what is **measured** (from YouTube), **derived** (arithmetic), **estimated** (a pattern with a
confidence level) and a **recommendation** (a suggestion to test, not a proven cause).

## What data goes where

- The plugin installs nothing on your computer, runs no server, and asks for no passwords, keys or Google sign-in.
- It reads only the export files you upload into your conversation. They are handled by Anthropic under the
  [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy). The publisher never receives them.
- Full policy: [PRIVACY.md](https://github.com/matteys001/youtube-claude-mcp/blob/main/PRIVACY.md).

## Live analytics

If the CreatorOS MCP tools (`youtube_*`) are connected, the skill uses them instead of an export, for live private
analytics, retention curves, search terms and comment questions. The CreatorOS MCP server is installed separately
(Claude Desktop or Claude Code) from the
[`local-server` branch](https://github.com/matteys001/youtube-claude-mcp/tree/local-server); a hosted version is
planned in [docs/REMOTE_CONNECTOR_PLAN.md](docs/REMOTE_CONNECTOR_PLAN.md).

## Contents

```
.claude-plugin/plugin.json
README.md
LICENSE
skills/youtube-channel-review/SKILL.md
```

License: MIT · Support: https://github.com/matteys001/youtube-claude-mcp/issues
