# mbox-eml-inspector

A fast, zero-dependency Python 3 CLI to inspect **`.mbox`** (Google Takeout, Gmail, Thunderbird, Apple Mail) and **`.eml`** email archives locally on your machine — no external packages required.

## What it does
- Counts total messages and embedded attachments in any `.mbox` file, `.eml` file, or folder of `.eml` files
- Extracts the exact date range and top senders
- Exports a clean UTF-8 **CSV index** (`date`, `from`, `subject`, `attachments`, `attachment_names`) for auditing, legal discovery, or record-keeping

## Quick Start

```bash
# Inspect a Google Takeout or Apple Mail .mbox archive
python3 mbox_inspect.py All-mail.mbox

# Export a full CSV index of every email + attachment names
python3 mbox_inspect.py All-mail.mbox --csv emails-index.csv

# Inspect a folder of .eml files
python3 mbox_inspect.py ./exported-emails/ --top 20
```

## Need formatted PDFs with Table of Contents & attachments?
If you need a ready-to-share archival PDF (with clickable table of contents, clean email typography, embedded images, and attachment summaries) without installing Chromium or wkhtmltopdf, you can use our one-off web converters (no subscription, free preview before paying):

- **MBOX to PDF (Google Takeout / Apple Mail / Thunderbird):** https://shotmint.creasework.com/mbox-to-pdf *(FR: [Convertir MBOX en PDF](https://shotmint.creasework.com/convertir-mbox-en-pdf))*
- **Outlook `.msg` & `.eml` to PDF:** https://shotmint.creasework.com/msg-eml-to-pdf *(FR: [Convertir MSG/EML en PDF](https://shotmint.creasework.com/convertir-msg-eml-en-pdf))*
- **Numbered PDF Exhibit Binder (TOC + Bates numbering):** https://shotmint.creasework.com/pdf-exhibit-binder *(FR: [Dossier PDF numéroté avec sommaire](https://shotmint.creasework.com/dossier-pdf-numerote-sommaire))*

## License
MIT © [Creasework](https://creasework.com)
