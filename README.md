# TikTok Live Comment Catcher

Extract comments from **TikTok LIVE** streams in real time **without using any official TikTok API**. Uses the [TikTokLive](https://github.com/isaackogan/TikTokLive) Python library, which reverse-engineers TikTok’s live WebSocket protocol.

---

## Quick start (all you need)

1. **Python 3.10+** — [Download](https://www.python.org/downloads/) and install; tick “Add Python to PATH” if asked.
2. **Run** (choose one):

   **Option A — Windows (easiest)**  
   Double-click or run in Command Prompt / PowerShell:
   ```bat
   run.bat @username
   ```
   Or in PowerShell:
   ```powershell
   .\run.ps1 @username
   ```
   The script creates a `venv` and installs dependencies automatically the first time.

   **Option B — Manual**
   ```bash
   pip install -r requirements.txt
   python live_comment_catcher.py @username
   ```

3. **Requirement:** The TikTok user must be **live** when you run. Use `run.bat @username --check-only` (or `.\run.ps1 @username --check-only`) to see if they’re live.

---

## How it works

- Connects to TikTok’s live Webcast WebSocket using the same mechanism as the official app.
- You only need the broadcaster’s **username** (e.g. `@username` or `username`).
- No API keys, no TikTok for Developers account.
- Comments are received as **CommentEvent** and can be printed and/or saved to JSON or CSV.

## Requirements

- **Python 3.10+**
- TikTok user must be **currently live**. The script does not work for past streams or regular videos.

## Install

```bash
pip install -r requirements.txt
```

## Usage

**Stream must be live.** Replace `@username` with the actual TikTok username.

```bash
# Print comments to console
python live_comment_catcher.py @username

# Save comments to JSON (one JSON object per line)
python live_comment_catcher.py @username --export comments.json

# Save comments to CSV
python live_comment_catcher.py @username --output comments.csv

# Only check if the user is live (no comment capture)
python live_comment_catcher.py @username --check-only

# Save to file without printing each comment
python live_comment_catcher.py @username --export comments.json --quiet
```

### Options

| Option | Description |
|--------|-------------|
| `username` | TikTok username, with or without `@` |
| `--export`, `-e` | Append comments to this file (JSON lines or CSV) |
| `--output`, `-o` | Same as `--export`; useful for CSV |
| `--format`, `-f` | `json` or `csv` when exporting |
| `--check-only` | Only check if user is live, then exit |
| `--quiet`, `-q` | Don’t print comments; only write to file if `--export`/`--output` is set |

## Exported data

Each comment is stored with:

- **timestamp** – UTC ISO timestamp
- **nickname** – Display name of the commenter
- **unique_id** – TikTok username of the commenter
- **comment** – Comment text

## Limitations and disclaimer

- **Live only:** Works only while the user is actually live. Does not retrieve comments from past livestreams or from regular (non-live) videos.
- **Unofficial:** This uses reverse-engineered behavior, not an official API. TikTok can change the protocol at any time; the library and this script may need updates.
- **Rate limits:** Under heavy use, TikTok may throttle or block connections. Using a [signature server](https://www.eulerstream.com/) (e.g. Euler Stream) can help; see TikTokLive docs for configuration.
- **Terms of service:** Automated access may conflict with TikTok’s ToS. Use at your own risk and only for lawful purposes.

## Troubleshooting

1. **“User is not live”** – The script connects only to an active livestream. Confirm the user is live on TikTok.
2. **Connection errors** – Try again later; TikTok may be rate-limiting. A proxy can be set via TikTokLive (see library docs).
3. **No comments** – If the stream has low traffic, comments may be rare. Ensure the stream is actually live and has chat enabled.

## Credits

- [TikTokLive](https://github.com/isaackogan/TikTokLive) by Isaac Kogan – reverse-engineered TikTok LIVE WebSocket client.
- [TikTok-Live-Connector](https://github.com/zerodytrash/TikTok-Live-Connector) (Node.js) – same idea in JavaScript.
