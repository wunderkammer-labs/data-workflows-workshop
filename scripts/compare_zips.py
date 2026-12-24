"""Check that a ZIP downloaded from a repository is the same file you reviewed."""

import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import BadZipFile, ZipFile


def contents(path: Path) -> dict[str, str]:
    with ZipFile(path) as archive:
        return {
            item.filename: sha256(archive.read(item)).hexdigest()
            for item in archive.infolist()
            if not item.is_dir()
        }


def differences(reviewed: Path, downloaded: Path) -> list[str]:
    """Return reasons the ZIPs differ. An empty list means they are the same file."""
    if reviewed.resolve() == downloaded.resolve():
        raise ValueError("Both paths point to the same file. Give the downloaded ZIP second.")
    ours, theirs = contents(reviewed), contents(downloaded)
    if reviewed.read_bytes() == downloaded.read_bytes():
        return []
    found = [f"Only in the reviewed ZIP: {name}" for name in sorted(ours.keys() - theirs.keys())]
    found += [f"Only in the downloaded ZIP: {name}" for name in sorted(theirs.keys() - ours.keys())]
    found += [f"Contents differ: {name}" for name in sorted(ours.keys() & theirs.keys()) if ours[name] != theirs[name]]
    return found or ["The files inside match, but one ZIP was rebuilt. It is not the ZIP you reviewed."]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("reviewed", type=Path, help="The ZIP you reviewed before uploading.")
    parser.add_argument("downloaded", type=Path, help="The ZIP you downloaded from the published record.")
    args = parser.parse_args()
    try:
        found = differences(args.reviewed, args.downloaded)
    except BadZipFile:
        parser.exit(1, "Could not compare: one of these files is not a complete ZIP. Download it again.\n")
    except (OSError, ValueError) as error:
        parser.exit(1, f"Could not compare: {error}\n")
    if found:
        parser.exit(1, "Different: the download is not the ZIP you reviewed.\n" + "".join(f"- {line}\n" for line in found))
    print("Same: the download is exactly the ZIP you reviewed.")


if __name__ == "__main__":
    main()
