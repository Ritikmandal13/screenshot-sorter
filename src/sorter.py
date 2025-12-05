from pathlib import Path
import shutil
import datetime
import os


def is_screenshot_file(path: Path) -> bool:
    """
    Heuristic: filenames that contain 'screenshot', 'screenshot_', 'img_', 'screen', 
    'スクリーンショット', or start with 'Screenshot' (case-insensitive).
    Also checks common image extensions.
    """
    txt = path.stem.lower()
    if not path.suffix.lower() in {'.png', '.jpg', '.jpeg', '.webp', '.bmp'}:
        return False
    keywords = ['screenshot', 'screen', 'screen_shot', 'screen-shot', 'img_', 'screencap', 'スクリーンショット']
    return any(k in txt for k in keywords)


def file_date_folder(path: Path, by='modified') -> str:
    """
    Returns a date string (YYYY-MM-DD) based on file's modified or created time.
    """
    if by == 'created' and os.name == 'nt':
        ts = path.stat().st_ctime
    else:
        ts = path.stat().st_mtime
    dt = datetime.datetime.fromtimestamp(ts)
    return dt.strftime('%Y-%m-%d')


def safe_move(src: Path, dest: Path) -> Path:
    """
    Safely move a file to destination, avoiding overwrites by appending a counter.
    """
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        # avoid overwrite: append counter
        base = dest.stem
        suf = dest.suffix
        i = 1
        while True:
            candidate = dest.with_name(f"{base}_{i}{suf}")
            if not candidate.exists():
                dest = candidate
                break
            i += 1
    shutil.move(str(src), str(dest))
    return dest


def generate_report(moves: list) -> str:
    """
    Generate a markdown report from a list of moves.
    
    Args:
        moves: list of tuples (src, dest, action)
    
    Returns:
        Markdown formatted string
    """
    lines = ["# Screenshot Sorter Report", "", f"Generated: {datetime.datetime.now().isoformat()}", ""]
    if not moves:
        lines.append("No files were moved.")
        return "\n".join(lines)
    lines.append("| Source | Destination | Action |")
    lines.append("|--------|-------------|--------|")
    for src, dest, action in moves:
        lines.append(f"| `{src}` | `{dest}` | {action} |")
    return "\n".join(lines)

