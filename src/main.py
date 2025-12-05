import argparse
from pathlib import Path
import time
import sys

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

from .sorter import is_screenshot_file, file_date_folder, safe_move, generate_report

console = Console()


def process_folder(folder: Path, target_root: Path, dry_run: bool = False, by_date_mode: str = 'modified') -> list:
    """
    Process all screenshot files in a folder and move them to dated subfolders.
    
    Args:
        folder: Source folder to scan
        target_root: Root folder for organized screenshots
        dry_run: If True, only show what would be done
        by_date_mode: 'modified' or 'created' timestamp for folder naming
    
    Returns:
        List of (source, destination, action) tuples
    """
    moves = []
    for p in folder.iterdir():
        if p.is_file() and is_screenshot_file(p):
            date_folder = file_date_folder(p, by=by_date_mode)
            dest = target_root / date_folder / p.name
            if dry_run:
                moves.append((str(p), str(dest), "DRY-RUN"))
                console.print(f"[yellow]DRY-RUN:[/yellow] {p} → {dest}")
            else:
                final = safe_move(p, dest)
                moves.append((str(p), str(final), "MOVED"))
                console.print(f"[green]MOVED:[/green] {p} → {final}")
    return moves


class NewFileHandler(FileSystemEventHandler):
    """Handler for watching new files in a directory."""
    
    def __init__(self, source: Path, target: Path, by_date_mode: str, dry_run: bool):
        self.source = Path(source)
        self.target = Path(target)
        self.by_date_mode = by_date_mode
        self.dry_run = dry_run

    def on_created(self, event):
        """Handle newly created files."""
        if not event.is_directory:
            p = Path(event.src_path)
            # Wait a moment for file to be fully written
            time.sleep(0.5)
            try:
                if is_screenshot_file(p):
                    date_folder = file_date_folder(p, by=self.by_date_mode)
                    dest = self.target / date_folder / p.name
                    if self.dry_run:
                        console.print(f"[yellow]DRY-RUN:[/yellow] {p} → {dest}")
                    else:
                        final = safe_move(p, dest)
                        console.print(f"[green]MOVED:[/green] {p} → {final}")
            except Exception as e:
                console.print(f"[red]Error processing {p}:[/red] {e}")


def watch_folder(source: Path, target: Path, by_date_mode: str, dry_run: bool):
    """
    Watch a folder for new screenshots and move them automatically.
    
    Args:
        source: Folder to watch
        target: Destination root folder
        by_date_mode: 'modified' or 'created'
        dry_run: If True, only show what would be done
    """
    event_handler = NewFileHandler(source, target, by_date_mode, dry_run)
    observer = Observer()
    observer.schedule(event_handler, str(source), recursive=False)
    observer.start()
    
    console.print(Panel(
        f"[bold cyan]Watching:[/bold cyan] {source}\n"
        f"[bold cyan]Target:[/bold cyan] {target}\n"
        f"[bold cyan]Mode:[/bold cyan] {'DRY-RUN' if dry_run else 'LIVE'}",
        title="Screenshot Sorter - Watch Mode",
        border_style="cyan"
    ))
    console.print("[dim]Press Ctrl+C to stop watching...[/dim]\n")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        observer.stop()
        console.print("\n[yellow]Stopping watcher...[/yellow]")
    observer.join()


def main():
    """Main entry point for Screenshot Sorter CLI."""
    parser = argparse.ArgumentParser(
        description="Screenshot Sorter - Automatically organize your screenshots into dated folders",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --source "~/Downloads" --dry-run          Preview what will be moved
  %(prog)s --source "~/Downloads"                    Move screenshots to dated folders
  %(prog)s --source "~/Desktop" --watch              Watch and auto-sort new screenshots
  %(prog)s --source "~/Downloads" --report report.md Generate a report of moved files
        """
    )
    parser.add_argument(
        "--source", "-s", 
        required=True, 
        help="Source folder (e.g., Downloads or Desktop)"
    )
    parser.add_argument(
        "--target", "-t", 
        required=False, 
        default=None, 
        help="Target root folder; default: <source>/Screenshots_Sorted"
    )
    parser.add_argument(
        "--dry-run", 
        action="store_true", 
        help="Show what will be moved without actually moving"
    )
    parser.add_argument(
        "--watch", 
        action="store_true", 
        help="Watch folder and move new screenshots automatically"
    )
    parser.add_argument(
        "--by", 
        choices=['modified', 'created'], 
        default='modified', 
        help="Use modified or created timestamp for date folders (default: modified)"
    )
    parser.add_argument(
        "--report", "-r", 
        default=None, 
        help="Path to save the markdown report"
    )
    args = parser.parse_args()

    source = Path(args.source).expanduser().resolve()
    
    if not source.exists():
        console.print(f"[red]Error:[/red] Source folder '{source}' does not exist!")
        sys.exit(1)
    
    if args.target:
        target = Path(args.target).expanduser().resolve()
    else:
        target = source / "Screenshots_Sorted"

    # Show banner
    banner = Text("📸 Screenshot Sorter", style="bold magenta")
    console.print(Panel(banner, border_style="magenta"))
    console.print()

    if args.watch:
        watch_folder(source, target, args.by, args.dry_run)
    else:
        console.print(f"[bold]Source:[/bold] {source}")
        console.print(f"[bold]Target:[/bold] {target}")
        console.print(f"[bold]Mode:[/bold] {'DRY-RUN' if args.dry_run else 'LIVE'}")
        console.print()
        
        moves = process_folder(source, target, dry_run=args.dry_run, by_date_mode=args.by)
        
        if not moves:
            console.print("[yellow]No screenshot files found to process.[/yellow]")
        else:
            console.print(f"\n[bold green]Processed {len(moves)} file(s)[/bold green]")
        
        if args.report:
            report_md = generate_report(moves)
            with open(args.report, "w", encoding="utf-8") as f:
                f.write(report_md)
            console.print(f"[cyan]Report written to:[/cyan] {args.report}")


if __name__ == "__main__":
    main()

