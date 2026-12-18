#!/usr/bin/env python3
"""Zero-dependency CLI to inspect .mbox (Google Takeout, Thunderbird, Apple Mail) and .eml archives locally.

Outputs message count, date range, top senders, attachment stats, and optional CSV index.
"""
import argparse
import csv
import email
import email.header
import email.utils
import mailbox
import os
import sys
from collections import Counter


def decode_hdr(val):
    if not val:
        return ""
    parts = []
    for text, enc in email.header.decode_header(val):
        if isinstance(text, bytes):
            parts.append(text.decode(enc or "utf-8", errors="replace"))
        else:
            parts.append(str(text))
    return "".join(parts).strip()


def inspect_message(msg):
    subj = decode_hdr(msg.get("Subject", ""))
    sender = decode_hdr(msg.get("From", ""))
    date_raw = msg.get("Date", "")
    dt = None
    try:
        dt = email.utils.parsedate_to_datetime(date_raw)
    except Exception:
        pass
    attachments = []
    if msg.is_multipart():
        for part in msg.walk():
            fn = part.get_filename()
            if fn:
                attachments.append(decode_hdr(fn))
    return {
        "date": dt.isoformat() if dt else date_raw,
        "from": sender,
        "subject": subj,
        "attachments": len(attachments),
        "attachment_names": "; ".join(attachments),
    }


def load_messages(path):
    if os.path.isdir(path):
        for fn in sorted(os.listdir(path)):
            if fn.lower().endswith(".eml"):
                with open(os.path.join(path, fn), "rb") as f:
                    yield email.message_from_binary_file(f)
    elif path.lower().endswith(".eml"):
        with open(path, "rb") as f:
            yield email.message_from_binary_file(f)
    else:
        mb = mailbox.mbox(path)
        for msg in mb:
            yield msg


def main():
    ap = argparse.ArgumentParser(description="Inspect .mbox or .eml email archives locally (zero dependencies).")
    ap.add_argument("path", help="Path to an .mbox file, a single .eml file, or a folder of .eml files")
    ap.add_argument("--csv", dest="csv_out", help="Optional path to export a clean CSV index of all emails")
    ap.add_argument("--top", type=int, default=10, help="Number of top senders to display (default: 10)")
    args = ap.parse_args()

    if not os.path.exists(args.path):
        sys.exit(f"File not found: {args.path}")

    rows = []
    senders = Counter()
    total_att = 0
    for msg in load_messages(args.path):
        info = inspect_message(msg)
        rows.append(info)
        senders[info["from"] or "(unknown)"] += 1
        total_att += info["attachments"]

    dates = sorted(r["date"] for r in rows if r["date"])
    print(f"Archive:     {args.path}")
    print(f"Messages:    {len(rows)}")
    print(f"Attachments: {total_att}")
    if dates:
        print(f"Date range:  {dates[0]} -> {dates[-1]}")
    print(f"\nTop {args.top} senders:")
    for s, cnt in senders.most_common(args.top):
        print(f"  {cnt:5d}  {s[:80]}")

    if args.csv_out:
        with open(args.csv_out, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["date", "from", "subject", "attachments", "attachment_names"])
            w.writeheader()
            w.writerows(rows)
        print(f"\nExported CSV index to {args.csv_out}")


if __name__ == "__main__":
    main()
