"""Check whether the notebook's consolidated datasets are available."""

import argparse
from pathlib import Path

DATASETS = (
    "away_team",
    "pbp",
    "away_team_score",
    "event",
    "home_team",
    "home_team_score",
    "round",
    "season",
    "time",
    "tournament",
    "venue",
    "odds",
    "statistics",
    "power",
    "votes",
)


def missing_datasets(directory: Path) -> list[str]:
    return [f"{name}_complete.parquet" for name in DATASETS if not (directory / f"{name}_complete.parquet").is_file()]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="Directory containing the consolidated Parquet files")
    args = parser.parse_args()
    if not args.directory.is_dir():
        parser.error(f"Not a directory: {args.directory}")
    missing = missing_datasets(args.directory)
    if missing:
        print(f"Missing {len(missing)} of {len(DATASETS)} files:")
        print("\n".join(missing))
        return 1
    print(f"All {len(DATASETS)} expected filenames are present; file contents were not checked.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
