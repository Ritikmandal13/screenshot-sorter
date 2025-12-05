# Auto-sort screenshots into dated folders with Screenshot Sorter

## Problem

I often end up with hundreds of screenshots mixed in my Downloads or Desktop folder. Searching or backing them up becomes painful. I wanted a tiny automation to keep screenshots organized automatically without manual effort.

## Solution

I built **Screenshot Sorter**, a lightweight Python tool that detects screenshot images and moves them into dated folders (`Screenshots_Sorted/YYYY-MM-DD/`). It supports `--dry-run` for previewing changes, `--watch` for real-time monitoring, and automatic report generation.

## How it works

- **Heuristics detect screenshots** by filename patterns (e.g., `Screenshot`, `screenshot_`, `img_`, `screen`, `screencap`) and by common image extensions (.png, .jpg, .jpeg, .webp, .bmp).
- **Files are grouped into date folders** using the file's modified or created timestamp.
- **Watch mode** uses `watchdog` library to monitor the folder and move new screenshots automatically as they appear.
- **Rich CLI output** provides colorful, easy-to-read feedback using the `rich` library.

## Key code snippets

### Detect screenshot files

```python
def is_screenshot_file(path: Path) -> bool:
    txt = path.stem.lower()
    if not path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}:
        return False
    keywords = ['screenshot', 'screen', 'img_', 'screencap']
    return any(k in txt for k in keywords)
```

### Move to date folder

```python
def file_date_folder(path: Path, by='modified') -> str:
    if by == 'created' and os.name == 'nt':
        ts = path.stat().st_ctime
    else:
        ts = path.stat().st_mtime
    dt = datetime.datetime.fromtimestamp(ts)
    return dt.strftime('%Y-%m-%d')
```

### Safe file moving (avoids overwrites)

```python
def safe_move(src: Path, dest: Path) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        base, suf, i = dest.stem, dest.suffix, 1
        while True:
            candidate = dest.with_name(f"{base}_{i}{suf}")
            if not candidate.exists():
                dest = candidate
                break
            i += 1
    shutil.move(str(src), str(dest))
    return dest
```

## Demo

1. **Dry-run** shows which files will be moved without actually moving them
2. **Apply mode** moves files to `Screenshots_Sorted/<date>/`
3. **Watch mode** runs continuously and moves new screenshots as they're created

## Try it

**GitHub:** https://github.com/RitikMandal/screenshot-sorter

### Quick start:

```bash
# Clone the repository
git clone https://github.com/RitikMandal/screenshot-sorter
cd screenshot-sorter

# Install dependencies
python -m pip install -r requirements.txt

# Preview what will be moved (dry-run)
python -m src.main --source "~/Downloads" --dry-run

# Actually move the files
python -m src.main --source "~/Downloads"

# Watch mode (auto-sort new screenshots)
python -m src.main --source "~/Desktop" --watch
```

## Features

- ✅ Automatic screenshot detection by filename patterns
- ✅ Organizes into YYYY-MM-DD dated folders
- ✅ Dry-run mode for safe previewing
- ✅ Watch mode for real-time auto-sorting
- ✅ Markdown report generation
- ✅ Handles duplicate filenames gracefully
- ✅ Cross-platform (Windows, macOS, Linux)

## Next steps

- Add image-content detection (OCR) to group screenshots by app (Slack, Chrome, VS Code)
- Add cloud backup integration (AWS S3, Google Drive)
- Create a simple GUI for non-technical users
- Add notification support when screenshots are sorted

---

*Built for Kiro Week 2 Challenge — Lazy Automation*

