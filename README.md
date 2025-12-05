# 📸 Screenshot Sorter

> Automatically detects screenshots in a folder and organizes them into dated folders.

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 🤔 Why?

Screenshots accumulate in Downloads/Desktop folders quickly. Finding that one screenshot from last week becomes a nightmare. This tool auto-sorts them into `Screenshots_Sorted/YYYY-MM-DD/` folders, making it easy to browse, search, and backup.

## ✨ Features

- 🔍 **Smart Detection** - Identifies screenshots by filename patterns
- 📁 **Dated Folders** - Organizes by modified or created timestamp
- 👀 **Dry-run Mode** - Preview changes before applying
- 👁️ **Watch Mode** - Auto-process new screenshots in real-time
- 📄 **Report Generation** - Creates markdown reports of all moves
- 🛡️ **Safe Moves** - Never overwrites files (appends counter if needed)

## 🚀 Quickstart

### 1. Clone and install

```bash
git clone https://github.com/RitikMandal/screenshot-sorter
cd screenshot-sorter
python -m pip install -r requirements.txt
```

### 2. Preview (Dry-run)

See what will be moved without actually moving anything:

```bash
python -m src.main --source "C:\Users\YourName\Downloads" --dry-run
```

### 3. Apply

Actually move the screenshots:

```bash
python -m src.main --source "C:\Users\YourName\Downloads"
```

### 4. Watch Mode

Keep running and auto-sort new screenshots as they appear:

```bash
python -m src.main --source "C:\Users\YourName\Desktop" --watch
```

### 5. Generate Report

Create a markdown report of all moves:

```bash
python -m src.main --source "C:\Users\YourName\Downloads" --report report.md
```

## 📋 CLI Options

| Option | Short | Description |
|--------|-------|-------------|
| `--source` | `-s` | Source folder to scan (required) |
| `--target` | `-t` | Target folder (default: `<source>/Screenshots_Sorted`) |
| `--dry-run` | | Preview changes without moving |
| `--watch` | | Watch folder and auto-sort new files |
| `--by` | | Use `modified` or `created` timestamp (default: `modified`) |
| `--report` | `-r` | Path to save markdown report |

## 📂 Folder Structure After Sorting

```
Downloads/
├── Screenshots_Sorted/
│   ├── 2025-12-01/
│   │   ├── Screenshot 2025-12-01 10.30.45.png
│   │   └── screenshot_game.png
│   ├── 2025-12-02/
│   │   └── Screenshot 2025-12-02 14.22.10.png
│   └── 2025-12-05/
│       └── screen_capture.jpg
└── ... (other non-screenshot files remain)
```

## 🔍 Detection Patterns

The tool identifies screenshots by looking for these keywords in filenames:
- `screenshot`
- `screen`
- `screen_shot` / `screen-shot`
- `img_`
- `screencap`
- `スクリーンショット` (Japanese)

Supported image extensions: `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`

## 📄 License

MIT License - see [LICENSE](LICENSE) file.

## 👤 Author

**Ritik Mandal**

---

*Built for Kiro Week 2 Challenge — Lazy Automation*

