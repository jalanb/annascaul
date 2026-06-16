#!/usr/bin/env python3.14

"""Tom Crean's map of local projects — knows every inch of the territory."""

import argparse
import os
import sys
import tomllib
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

TOML_PATH = Path(__file__).parent / "tom.toml"


def load_map() -> dict:
    """Load the project map from tom.toml."""
    with TOML_PATH.open("rb") as f:
        return tomllib.load(f)


def toml_age() -> str:
    """Return age of tom.toml as a human-readable string."""

    def format_delta(seconds: int) -> str:
        parts: list[str] = []
        for unit, size in [("d", 86400), ("h", 3600), ("m", 60), ("s", 1)]:
            value, seconds = divmod(seconds, size)
            if value or parts:
                parts.append(f"{value}{unit}")
        return " ".join(parts) if parts else "0s"

    mtime = TOML_PATH.stat().st_mtime
    delta = int((datetime.now() - datetime.fromtimestamp(mtime)).total_seconds())
    return format_delta(delta)


@dataclass
class Tom:
    """Knows every inch of the territory — disk layouts, clones, projects.

    Tom Shackleton left Annascaul to go exploring
    """
    root: Path = Path("/opt/clones/github/jalanb")

    def find_all(self) -> list[Path]:
        """Walk from root, return every .git parent."""
        return []

    def find_recent(self, since: str) -> list[Path]:
        """Walk from root, filter by mtime >= since."""
        return []


@dataclass
class Nell:
    """Curates and collates — keywords, tasting notes, project connections."""
    data = load_map()
    tom: Tom = Tom()

    def __post_init__(self):
        self.tom = Tom(Path(self.data.get("meta", {}).get("root", "")))

    def show(self) -> int:
        """Print project → keyword table."""
        col = max(len(_) for _ in self.data) + 2
        for name, info in self.data.items():
            keywords = ", ".join(info.get("keywords", []))
            print(f"{name:<{col}} {keywords}")
        return os.EX_OK

    def map_projects(self, projects: list[Path]) -> int:
        """Assign keywords and merge into tom.toml."""
        print("# map_projects: not yet implemented", file=sys.stderr)
        return os.EX_UNAVAILABLE

    def scan(self) -> int:
        """Scan filesystem and rebuild tom.toml."""
        return self.map_projects(self.tom.find_all())

    def rescan(self, since: str) -> int:
        """Scan recent filesystem changes and rebuild tom.toml."""
        return self.map_projects(self.tom.find_recent(since))


@dataclass
class Ernest:
    """Leads the expedition, decides what happens next."""

    nell = Nell()

    def handle(self, args: argparse.Namespace) -> bool:
        """Dispatch command to Nell with clean arguments."""
        match args.command:
            case "show":
                self.nell.show()
            case "scan":
                self.nell.scan()
            case "rescan":
                self.nell.rescan(args.since or toml_age())
            case _:
                return False
        return True


def main() -> int:
    """Entry point."""
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("show", help="Show project→keyword map")
    sub.add_parser("scan", help="Scan filesystem deeply and build new map")
    rescan_cmd = sub.add_parser("rescan", help="Scan recent changes and rebuild map")
    rescan_cmd.add_argument(
        "--since", default=None, help="Timespec, e.g. '1w' (default: age of tom.toml)"
    )
    args = parser.parse_args()
    if Ernest().handle(args):
        return os.EX_OK

    parser.print_help()
    return os.EX_USAGE


if __name__ == "__main__":
    sys.exit(main())
