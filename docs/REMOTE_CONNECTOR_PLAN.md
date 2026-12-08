# CreatorOS hosted connector: plan

Goal: run CreatorOS at a public `https://` URL so it works in claude.ai (web and mobile), Claude Desktop and Claude Code,
can be listed in the directory as an **MCP connector**, and can be added to the plugin without a local server.
The directory accepts remote servers from unverified organizations; only local servers need a Verified organization.

## What changes from the local server

| Area | Local server today | Hosted connector |
|---|---|---|
| Transport | stdio | Streamable HTTP at `/mcp` |
| Who signs in | One person, on their own computer | Many creators; each signs in with their own Google account |
| Google OAuth client | Each user creates their own in Google Cloud | One CreatorOS **Web application** client owned by the publisher |
| Claude ↔ server auth | None (local process) | MCP authorization (OAuth 2.1): CreatorOS acts as the authorization server and uses Google sign-in to identify the creator |
| Token storage | Encrypted files in `~/.creatoros` | Encrypted per-user rows in a database (Postgres); encryption key in the host's secret store |
| History (snapshots, recommendations) | SQLite | Same tables in Postgres, keyed by user and channel |
| Comments API key | User's own key | One publisher key, server-side only |

The intelligence code (`creatoros/intelligence.py`, `analytics_client.py`, `youtube_client.py`) is reused unchanged;
the work is in `server.py` (HTTP transport), `auth.py` (web OAuth flow, per-user tokens) and `store.py` (Postgres).

## Steps

1. **Domain and policies.** Choose the URL (for example `https://mcp.matteys.com`). Publish the privacy policy and terms on
   `matteys.com` (Google verification wants them on a domain you own).
2. **Google Cloud.** Create one project, enable YouTube Data API v3 and YouTube Analytics API, create a *Web application*
   OAuth client with redirect `https://mcp.matteys.com/oauth/google/callback`, configure the consent screen with
   `youtube.readonly` and `yt-analytics.readonly`.
3. **Server changes.** Streamable HTTP transport; MCP OAuth endpoints (metadata, dynamic client registration, authorize,
   token) using Google as the sign-in step; per-user encrypted token store; rate limits per user; structured logs without
   tokens or video content.
4. **Hosting.** A container host with a managed Postgres (Google Cloud Run + Cloud SQL, Fly.io, Render or Railway).
   Secrets: Google client secret, API key, token-encryption key.
5. **Google verification.** Submit the consent screen for verification (scope justifications and a short demo video of
   the sign-in and a tool call). Until approved, the app is limited to test users.
6. **Test** in claude.ai (Settings → Connectors → Add custom connector → the URL), Claude Desktop and Claude Code.
7. **Directory.** Submit the URL as an **MCP connector**, then add it to the plugin by creating `.mcp.json` at the repository root:

   ```json
   {
     "mcpServers": {
       "creatoros": { "type": "http", "url": "https://mcp.matteys.com/mcp" }
     }
   }
   ```

   The skill already prefers the `youtube_*` tools when they are present, so no skill change is needed.

## Decisions needed from the publisher

- Domain/subdomain for the server.
- Hosting provider and budget (a small always-on container plus a managed database).
- Whether to start Google verification now (it can take several weeks).
