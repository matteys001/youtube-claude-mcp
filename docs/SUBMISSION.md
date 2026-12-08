# Claude Directory Submission — CreatorOS

## Which route

Since **25 September 2026** the Claude directory takes submissions through the developer portal
(https://claude.ai/directory/manage, paid plans). It offers two options:

| Option | For | CreatorOS? |
|---|---|---|
| **MCP connector** | A remote server reachable at an `https://` URL | ❌ Not yet — CreatorOS runs locally (Phase 6 would host it) |
| **Plugin bundle** | A GitHub repo with `.claude-plugin/plugin.json` (skills, local or remote MCP servers) | ✅ **Use this** |

Local desktop extensions (MCPB) are no longer accepted as standalone listings; a local server must ship inside a plugin.
Local MCP servers in plugins load in **Cowork (on the user's computer) and Claude Code**, not in claude.ai web chat.

## Readiness (0.4.0)

| Check | Status |
|---|---|
| Plugin folder `plugin/` with `.claude-plugin/plugin.json` | ✅ |
| No local MCP server in the plugin (no `.mcp.json`, launcher or lockfile) | ✅ |
| Reads no credentials from the user's machine; no keys or settings needed | ✅ |
| Only readable text files (skill, reference, stdlib Python script) | ✅ |
| README with what it does, how to use it, what data goes where | ✅ `plugin/README.md` |
| Privacy policy, terms, MIT license | ✅ |

## Portal steps (Plugin bundle)

1. Portal → **Submit** → **Plugin bundle**.
2. **Repository:** `matteys001/youtube-claude-mcp` · **Plugin path:** `plugin` · **Branch:** `main`.
3. **Validate.** Expect no blocking findings.
4. **Data-handling answers:**
   - Reads personal data? **Only what the user uploads**: their own YouTube Studio export files, in the conversation.
   - Stores data? **No.** The plugin has no server and no storage.
   - Sends data anywhere? **No.** No network calls; the script only reads the file it is given.
   - Intended for under-18s? **No.**
5. Submit and watch the scan result and reviewer notes.

## Google OAuth (for a smooth public release)

Today each user creates their own Google Cloud OAuth client and, in Testing mode, re-signs in every 7 days.
For broad use: create one CreatorOS **Desktop app** client, ship it as `creatoros/oauth_client.json` (the code picks it up automatically),
publish the Google app and complete Google verification for `youtube.readonly` and `yt-analytics.readonly`
(needs homepage, privacy policy on your domain, scope justification, demo video).

## Next: MCP connector listing (Phase 6)

Detailed plan: [REMOTE_CONNECTOR_PLAN.md](REMOTE_CONNECTOR_PLAN.md).

Host CreatorOS as a remote server (Streamable HTTP, OAuth 2.0, per-user tenant isolation) to work in claude.ai chat and on mobile,
then submit it as an **MCP connector** and pair it with this plugin.

## Validation report (portal) — how each item is handled

| Portal item | Type | Resolution |
|---|---|---|
| Unpinned uvx launcher | **Blocking** | Fixed in 0.3.1: `uv.lock` committed, `uv run --locked` |
| Server start line not accepted | Info | Fixed: `.mcp.json` runs `python ${CLAUDE_PLUGIN_ROOT}/launch.py` |
| MCP server command wasn't read | Policy hold | Fixed: literal path under `${CLAUDE_PLUGIN_ROOT}` |
| Uses a credential from the user's machine | Policy hold | Intentional: Cowork cannot collect plugin settings, so the user's own Google OAuth client file and optional API key are read from `~/.creatoros`, created by the user during setup (README > Configuration) |
| Files the validator couldn't inspect (`dist/*.mcpb`) | Policy hold | Fixed: removed from repo |
| Image file the code could run (`icon.png`) | Policy hold | Plain PNG used only as the listing/extension icon — reviewer confirms |
| Contains a download-and-run command | Note | Only in README install instructions for `uv`; nothing to change |
| Local MCP server: not on claude.ai | Info | Expected: works in Cowork and Claude Code |
| Server env name not accepted | Fix | Fixed in 0.3.2: env vars use `CLAUDE_PLUGIN_OPTION_<KEY>` |
| `uv.lock` too large to inspect | Policy hold | Standard lockfile (pins every package + hashes); required by the pinning rule — reviewer checks |
| `launch.py` not followed | Policy hold | Small readable Python launcher that runs `uv run --locked` — reviewer checks |
| Local MCP servers accepted only from Verified organizations | **Blocking** (Dec 2026) | Fixed in 0.4.0: plugin moved to `plugin/`, skills-only; hosted connector planned in `REMOTE_CONNECTOR_PLAN.md` |
| May use a credential from the user's machine (2) | **Blocking** | Fixed in 0.4.0: the plugin reads no files from the user's machine; credentials only matter for the separately installed local server |
| `uv.lock` couldn't be inspected | **Blocking** | Fixed in 0.4.0: lockfile and launcher removed (no local server in the plugin) |
