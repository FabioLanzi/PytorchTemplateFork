"""
Utilities to remove files and code related to the toy sorting problem.
"""

import time
from typing import List

from path import Path
from rich import box
from rich.align import Align
from rich.console import Console
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

console = Console()


ASCII_TITLE = """
  _____                    _       _        ____ _
 |_   _|__ _ __ ___  _ __ | | __ _| |_ ___ / ___| | ___  __ _ _ __   ___ _ __
   | |/ _ \\ '_ ` _ \\| '_ \\| |/ _` | __/ _ \\ |   | |/ _ \\/ _` | '_ \\ / _ \\ '__|
   | |  __/ | | | | | |_) | | (_| | ||  __/ |___| |  __/ (_| | | | |  __/ |
   |_|\\___|_| |_| |_| .__/|_|\\__,_|\\__\\___|\\____|_|\\___|\\__,_|_| |_|\\___|_|
                    |_|
"""

FILES_TO_REMOVE: List[Path] = [
    Path("configs/toySorter.yaml"),
    Path("experiments/exp_toysort.py"),
    Path("dataloaders/toy_dataloader.py"),
    Path("models/transformer.py"),
]

TARGET_FILE = Path("run.py")

LINES_TO_DELETE: List[str] = [
    "from experiments.exp_toysort import ToySortExperiment, CustomCrossEntropyLoss",
    "from models.transformer import Transformer",
    '    "toysort": {"experiment": ToySortExperiment, "criterion": CustomCrossEntropyLoss},',
    '    "transformer": {"model": Transformer},',
    '        elif config.dataloader == "toysort_ds":',
    "            from dataloaders.toy_dataloader import get_dataloaders",
]


def warn_and_confirm() -> None:
    """
    Warn the user about the script's actions and wait for confirmation.

    Keys:
        - ENTER to continue
        - Ctrl+C to cancel
    """
    warning = (
        "[bold yellow]READ CAREFULLY:[/bold yellow] "
        "This script will remove all the files regarding the toy sorting problem, "
        "delete the relative lines from the entry point and finally disappear itself."
        "\n\nPress ⏎ ENTER to continue or Ctrl+C to cancel."
    )
    console.print(Panel(warning, border_style="yellow", box=box.ROUNDED))
    input()


def remove_files(paths: List[Path]) -> None:
    """
    Remove the specified files if they exist, and report the results in a table.

    Args:
        paths: List of file paths to remove.

    Raises:
        Exception: If any file operation fails.
    """
    console.print("\n[bold]Removing files...[/bold]")
    table = Table(box=box.SIMPLE_HEAVY)
    table.add_column("Path", style="bold")
    table.add_column("Result")

    for p in paths:
        if p.exists():
            p.remove()
            table.add_row(str(p), "[green]Removed[/green]")
        else:
            table.add_row(str(p), "[yellow]File not found[/yellow]")

    console.print(table)


def clean_file(file_path: str, substrings: List[str]) -> None:
    """
    Remove all the lines from the file that contain any of the specified substrings.

    Args:
        file_path (str): The path to the file to be cleaned.
        substrings (List[str]): A list of substrings.
            Any line containing any of these substrings will be removed.
    """

    console.print(f"\n[bold]Cleaning {file_path}...[/bold]")

    if not Path(file_path).exists():
        console.print(f"[yellow]Target file not found:[/yellow] {file_path}")
        return

    txt = Path(file_path).read_text("utf-8")
    lines = txt.splitlines()

    clean_lines = []
    is_already_clean = True
    for line_idx, line in enumerate(lines):
        if any(substring in line for substring in substrings):
            console.print(f"[green]Deleted line {line_idx + 1}:[/green] {line.strip()}")
            is_already_clean = False
        else:
            clean_lines.append(line)

    if is_already_clean:
        console.print(f"[yellow]Nothing to clean in {file_path}[/yellow]")
        return

    # Write the cleaned lines back to the file
    Path(file_path).write_text("\n".join(clean_lines) + "\n")


def countdown_and_self_destruct(seconds: int = 5) -> None:
    """
    Show a countdown and attempt to delete this script file.

    Args:
        seconds: Number of seconds for the countdown.
    """
    console.print()
    with Live(refresh_per_second=10) as live:
        for i in range(seconds, 0, -1):
            msg = Align.center(
                Panel(
                    f"This script will self-destruct in [bold red]{i}[/] second(s).",
                    border_style="red",
                    box=box.HEAVY,
                ),
                vertical="middle",
            )
            live.update(msg)
            time.sleep(1)

    console.print("\n[bold red]Self-destructing now![/bold red]")

    script_path = Path(__file__).absolute()
    script_path.remove()

    console.clear()
    footer = (
        "Cleanup done. "
        "Please add working dataloader, model, and experiment as needed. "
        "Enjoy!"
    )
    console.print(Panel(footer, border_style="green", box=box.ROUNDED))


def main() -> None:
    """
    Entry point of the cleanup script.

    It performs the following steps:
        1. Displays a warning and waits for user confirmation.
        2. Removes specified files related to the toy sorting problem.
        3. Cleans the target file by removing specified lines.
        4. Shows a countdown and attempts to delete itself.
    """
    console.print(Text(ASCII_TITLE, justify="center", style="bold blue"))
    warn_and_confirm()
    remove_files(FILES_TO_REMOVE)
    clean_file(TARGET_FILE, LINES_TO_DELETE)
    countdown_and_self_destruct(5)


if __name__ == "__main__":
    main()
