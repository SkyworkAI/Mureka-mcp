<p align="center">
  <img src="https://raw.githubusercontent.com/Mureka-ai/mcp/main/assets/logo.png" alt="Mureka Logo" width="96" height="96" />
</p>

<h1 align="center">Mureka MCP Server</h1>

<p align="center">
  <strong>Official Remote Model Context Protocol (MCP) Server for Mureka</strong><br/>
  Create AI music, remix tracks, split stems, build custom voice characters, and produce music videos directly from your AI assistant.
</p>

<p align="center">
  <a href="https://www.mureka.ai"><img src="https://img.shields.io/badge/Website-mureka.ai-00D4E5?style=flat-square" alt="Website" /></a>
  <a href="https://registry.modelcontextprotocol.io/v0.1/servers/ai.mureka%2Fmureka/versions"><img src="https://img.shields.io/badge/MCP%20Registry-ai.mureka%2Fmureka-111827?style=flat-square" alt="Official MCP Registry" /></a>
  <a href="https://glama.ai/mcp/connectors/ai.mureka/mureka"><img src="https://img.shields.io/badge/Glama-Verified%20%26%20Healthy-10B981?style=flat-square" alt="Glama" /></a>
  <a href="https://github.com/Mureka-ai/mcp/blob/main/LICENSE"><img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="MIT License" /></a>
</p>

---

## Overview

The official Mureka MCP Server (`ai.mureka/mureka`) is now a **hosted remote MCP server** — its canonical repository is [Mureka-ai/mcp](https://github.com/Mureka-ai/mcp).

Connect AI assistants and coding agents—including **ChatGPT**, **Claude**, **Claude Code**, **Codex**, **VS Code / GitHub Copilot**, **Cursor**, and **Gemini**—directly to your Mureka account over **Streamable HTTP** with **OAuth 2.1**.

> [!IMPORTANT]
> **Hosted Remote Server Only — No Local Install, No API Key Required**
> - Always connect directly to **`https://mcp.mureka.ai/mcp`** using **Streamable HTTP** and **OAuth 2.1**.
> - **Do not** install legacy local packages (such as `uvx mureka-mcp`) and **do not** configure `MUREKA_API_KEY`. The hosted remote server supersedes legacy local API-key wrappers with zero local dependencies, automatic OAuth sign-in, and all **30 official tools** (Music, Remix, Stems, Voice Characters, Audio Analysis, and Music Video creation).

- **Official Endpoint**: `https://mcp.mureka.ai/mcp`
- **Transport**: Streamable HTTP (`streamable-http`)
- **Authentication**: OAuth 2.1 with PKCE & Dynamic Client Registration (sign in with your Mureka account)
- **Official Registry ID**: `ai.mureka/mureka`

---

## Quick Setup

### ChatGPT (Web)
1. Open **Settings → Apps & Connectors** (or **Connectors**) and choose **Add Custom MCP / Connector**.
2. Set the server URL to:
   ```text
   https://mcp.mureka.ai/mcp
   ```
3. Complete the Mureka OAuth sign-in flow when prompted.

### Claude (Web & Desktop)
1. Go to **Settings → Connectors → Add custom connector**.
2. Enter the Remote MCP server URL:
   ```text
   https://mcp.mureka.ai/mcp
   ```
3. Click **Connect** and sign in with your Mureka account.

### Claude Code
```bash
claude mcp add --transport http mureka https://mcp.mureka.ai/mcp
```

### Codex CLI
```bash
codex mcp add mureka --url https://mcp.mureka.ai/mcp
```

### VS Code / GitHub Copilot
Add to your workspace `.vscode/mcp.json` (or user MCP configuration):
```json
{
  "servers": {
    "mureka": {
      "type": "http",
      "url": "https://mcp.mureka.ai/mcp"
    }
  }
}
```

### Cursor
Add to `~/.cursor/mcp.json`:
```json
{
  "mcpServers": {
    "mureka": {
      "url": "https://mcp.mureka.ai/mcp"
    }
  }
}
```

### Other MCP Clients
Any client supporting **Streamable HTTP** and **MCP OAuth 2.1** (RFC 9728 / RFC 8414 / Dynamic Client Registration) can connect directly to:
```text
https://mcp.mureka.ai/mcp
```

---

## Available Tools (30)

### Music Creation & Editing
| Tool | Description |
|---|---|
| `song-create` | Generate full songs (vocals + lyrics) or instrumentals from prompts, lyrics, reference audio, or voice characters (`dry_run=true` supported for live credit quotes). |
| `song-extend` | Extend an existing Mureka song seamlessly from a chosen timestamp. |
| `remix-prepare` | Prepare an owned song or uploaded audio resource for remixing (0 credits). |
| `song-remix` | Remix an owned song or uploaded audio track into a new style, mood, or arrangement. |
| `audio-analyze` | Analyze an owned song or uploaded audio resource for genre, mood, BPM, instrumentation, and song structure. |

### Stems Separation
| Tool | Description |
|---|---|
| `song-stems-create` | Split an owned song into separate audio stems (vocals, drums, bass, instruments, etc.). |
| `song-stems-get` | Check stem separation progress and list available stems. |
| `song-stems-download` | Export direct HTTPS download links for separated stems (MP3 / WAV). |

### Voice Characters
| Tool | Description |
|---|---|
| `characters-list` | Browse or search Mureka Character voices usable with `song-create`. |
| `character-get` | Fetch full details, bio, and preview audio for a Mureka Character. |
| `character-prepare` | Step 1 of creating a custom voice character: extract a vocal stem from an uploaded audio file or owned song (0 credits). |
| `character-create` | Step 2 of creating a custom voice character from a prepared vocal stem (`dry_run=true` supported). |

### Music Video (MV) Creation
| Tool | Description |
|---|---|
| `mv-upload-create` | Request a presigned upload URL for an MV reference image (`.png`, `.jpg`, `.webp`) or video (`.mp4`, `.mov`). |
| `mv-upload-complete` | Finalize an MV reference image or video upload. |
| `mv-image-create` | Generate storyboard frames and still shots for a music video (`dry_run=true` supported). |
| `mv-video-create` | Render animated video clips from prompts and/or reference frames (`dry_run=true` supported). |
| `mv-task-get` | Poll status and retrieve rendered asset IDs/URLs for MV image, video, or save tasks. |
| `mv-save` | Stitch 1–120 generated MV clips with an owned Mureka song soundtrack and save the finished MV to your library (free, 0 credits). |

### Library, Uploads & Tasks
| Tool | Description |
|---|---|
| `library-list` | List and search your Mureka song library with cursor pagination. |
| `song-get` | Fetch full metadata, plain/timed lyrics, and audio URLs for a song. |
| `song-download` | Export a direct HTTPS download link (MP3 or WAV) for an owned song. |
| `upload-create` | Request a presigned HTTPS PUT upload URL for a local audio file. |
| `upload-complete` | Finalize an uploaded audio file into a reusable `resource_id`. |
| `resource-list` | List your uploaded audio resources. |
| `task-get` | Check the status and outputs of a song generation, extend, or remix task. |
| `task-wait` | Wait for an in-flight song generation task to finish and return final results. |

### Account & Models
| Tool | Description |
|---|---|
| `whoami` | Inspect the authenticated Mureka user profile and granted OAuth scopes. |
| `models-list` | List available music and MV models with live credit pricing and specifications. |
| `account-usage` | Check live credit balance (monthly, purchased, daily, and bonus breakdowns) and plan tier. |
| `account-upgrade` | Get subscription upgrade and credit top-up links with shortfall estimates. |

---

## Example Prompts

- *"Write an upbeat city-pop track about a midnight drive in Tokyo, quote the credits first, then generate it."*
- *"Analyze my latest song in Mureka for BPM, mood, and instruments, then remix it into an acoustic folk version."*
- *"Split the stems for my newest track and give me the WAV download link for the vocals."*
- *"Show me available voice characters with a warm husky tenor voice and generate a ballad using that voice."*
- *"Create a 4-shot cyberpunk storyboard and video clips synced to my latest track, then save the final MV."*

---

## Authentication & Security

- **OAuth 2.1 + PKCE**: Clients authenticate via standard MCP OAuth discovery (`/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`).
- **Granular Scopes**: `profile:read`, `library:read`, `library:write`, `credits:spend`, `download`, `voices:write`, and `offline_access`.
- **Safe Cost Preview**: Paid generation tools support `dry_run=true` so assistants can quote exact credit costs and check balances before charging.
- You can revoke connected MCP clients anytime from your Mureka account settings.

---

## Feedback & Issues

Have a bug report, feature request, or integration question?
- Open an issue in [GitHub Issues](https://github.com/Mureka-ai/mcp/issues).
- Visit [mureka.ai](https://www.mureka.ai) for account and product documentation.

---

## License

This repository's documentation and metadata are licensed under the [MIT License](https://github.com/Mureka-ai/mcp/blob/main/LICENSE).
