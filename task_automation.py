"""Move .jpg files from one folder into another.

Only files directly inside the source folder are considered. Run this module
with ``python task_automation.py`` and enter the source and destination
folders when prompted. The destination is created when needed.
"""

import argparse
import shutil
from pathlib import Path
from typing import Callable, List, Tuple


def move_jpg_files(source: Path, destination: Path) -> Tuple[List[str], List[str]]:
    """Move direct .jpg files and report files skipped due to name conflicts.

    Matching is case-insensitive for the ``.jpg`` extension. Subdirectories
    are not searched, and an existing destination file is never replaced.

    Args:
        source: Existing folder containing files to inspect.
        destination: Folder that receives matching files.

    Returns:
        A pair containing the moved filenames and skipped conflicting filenames.

    Raises:
        NotADirectoryError: If the source does not exist or is not a folder.
        ValueError: If source and destination resolve to the same folder.
        OSError: If a folder cannot be created or a file cannot be moved.
    """
    source = source.expanduser().resolve()
    destination = destination.expanduser().resolve()

    if not source.is_dir():
        raise NotADirectoryError("Source folder does not exist or is not a directory: {}".format(source))
    if source == destination:
        raise ValueError("Source and destination folders must be different.")

    destination.mkdir(parents=True, exist_ok=True)
    moved = []
    skipped = []

    for item in source.iterdir():
        if not item.is_file() or item.suffix.lower() != ".jpg":
            continue

        target = destination / item.name
        if target.exists():
            skipped.append(item.name)
            continue
        shutil.move(str(item), str(target))
        moved.append(item.name)

    return moved, skipped


def main(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> None:
    """Prompt for folders, move matching files, and print a summary."""
    parser = argparse.ArgumentParser(description="Move .jpg files from a folder to a new folder.")
    parser.parse_args()

    source_input = input_fn("Source folder: ").strip().strip('"')
    if not source_input:
        parser.error("Source folder is required.")
    destination_input = input_fn("Destination folder: ").strip().strip('"')
    if not destination_input:
        parser.error("Destination folder is required.")

    try:
        moved, skipped = move_jpg_files(Path(source_input), Path(destination_input))
    except (NotADirectoryError, OSError, ValueError) as error:
        parser.error(str(error))

    output_fn("Successfully moved {} .jpg file(s).".format(len(moved)))
    if skipped:
        output_fn("Skipped existing destination file(s): " + ", ".join(skipped))
    if not moved and not skipped:
        output_fn("No .jpg files were found in the source folder.")


if __name__ == "__main__":
    main()
