#!/usr/bin/env python3
"""
TikTok Live Comment Catcher — Extract comments from TikTok LIVE without any official API.

Uses the TikTokLive library (reverse-engineered WebSocket) to connect to a creator's
livestream and receive CommentEvent in real time. No API keys required.

Usage:
    python live_comment_catcher.py @username
    python live_comment_catcher.py username --export comments.json
    python live_comment_catcher.py @user --format csv --output comments.csv
"""

import argparse
import asyncio
import json
import sys
from datetime import datetime
from pathlib import Path

from TikTokLive import TikTokLiveClient
from TikTokLive.events import (
    ConnectEvent,
    DisconnectEvent,
    CommentEvent,
    LiveEndEvent,
)


def normalize_username(raw: str) -> str:
    """Return username without leading @."""
    return raw.lstrip("@").strip() or raw


def build_comment_record(event: CommentEvent) -> dict:
    """Build a serializable dict from CommentEvent."""
    return {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "nickname": getattr(event.user, "nickname", "") or "",
        "unique_id": getattr(event.user, "unique_id", "") or "",
        "comment": getattr(event, "comment", "") or "",
    }


def main():
    parser = argparse.ArgumentParser(
        description="Extract comments from a TikTok LIVE stream (no official API)."
    )
    parser.add_argument(
        "username",
        help="TikTok username (e.g. @user or user)",
    )
    parser.add_argument(
        "--export",
        "-e",
        metavar="FILE",
        help="Append comments to JSON file (one JSON object per line)",
    )
    parser.add_argument(
        "--output",
        "-o",
        metavar="FILE",
        help="Write comments to CSV file (with header)",
    )
    parser.add_argument(
        "--format",
        "-f",
        choices=("json", "csv"),
        default="json",
        help="Format when using --export (default: json)",
    )
    parser.add_argument(
        "--check-only",
        action="store_true",
        help="Only check if user is live, then exit",
    )
    parser.add_argument(
        "--quiet",
        "-q",
        action="store_true",
        help="Do not print comments to stdout (only export if --export/--output)",
    )
    args = parser.parse_args()

    unique_id = normalize_username(args.username)
    if not unique_id:
        parser.error("Username is required")

    export_path = Path(args.export) if args.export else None
    output_path = Path(args.output) if args.output else None
    if args.format == "csv" and not output_path and export_path:
        output_path = export_path.with_suffix(".csv")
    if output_path and not export_path:
        export_path = output_path

    client = TikTokLiveClient(unique_id=unique_id)
    comments_list = []  # for CSV buffer

    @client.on(ConnectEvent)
    async def on_connect(_: ConnectEvent):
        print(f"Connected to @{unique_id} (room: {client.room_id})", file=sys.stderr)
        if export_path and (args.format == "csv" or str(export_path).endswith(".csv")):
            if not export_path.exists():
                with open(export_path, "w", encoding="utf-8") as f:
                    f.write("timestamp,nickname,unique_id,comment\n")

    @client.on(CommentEvent)
    async def on_comment(event: CommentEvent):
        record = build_comment_record(event)
        if not args.quiet:
            print(f"{record['nickname']} -> {record['comment']}")

        if export_path:
            if args.format == "csv" or (output_path and str(output_path).endswith(".csv")):
                comments_list.append(record)
                line = f"{record['timestamp']},{_csv_escape(record['nickname'])},{_csv_escape(record['unique_id'])},{_csv_escape(record['comment'])}\n"
                with open(export_path, "a", encoding="utf-8") as f:
                    f.write(line)
            else:
                with open(export_path, "a", encoding="utf-8") as f:
                    f.write(json.dumps(record, ensure_ascii=False) + "\n")

    @client.on(DisconnectEvent)
    async def on_disconnect(_: DisconnectEvent):
        print("Disconnected.", file=sys.stderr)

    @client.on(LiveEndEvent)
    async def on_live_end(_: LiveEndEvent):
        print("Live ended.", file=sys.stderr)

    def _csv_escape(s: str) -> str:
        if s is None:
            return ""
        s = str(s)
        if "," in s or '"' in s or "\n" in s:
            return '"' + s.replace('"', '""') + '"'
        return s

    async def run_client():
        if args.check_only:
            is_live = await client.is_live()
            print(f"@{unique_id} is {'LIVE' if is_live else 'not live'}")
            return
        await client.connect()

    try:
        asyncio.run(run_client())
    except KeyboardInterrupt:
        print("\nStopped by user.", file=sys.stderr)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
