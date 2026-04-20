import argparse
import sys
from pathlib import Path

from tabulate import tabulate

from reports import get_report_builder, get_report_columns
from services.csv_reader import read_csv_files


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Build reports from YouTube CSV stats."
    )

    parser.add_argument(
        "--files",
        nargs="+",
        required=True,
        help="One or more CSV files with YouTube video metrics.",
    )

    parser.add_argument(
        "--report",
        required=True,
        help="Report name. Available report: clickbait.",
    )

    return parser.parse_args(argv)


def format_table(rows: list[dict[str, str | float]], columns: list[str]) -> str:
    table_data = [[row[column] for column in columns] for row in rows]
    return tabulate(table_data, headers=columns, tablefmt="grid")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)

    report_builder = get_report_builder(args.report)
    if report_builder is None:
        print(f"Error: unknown report '{args.report}'", file=sys.stderr)
        return 1

    file_paths = [Path(file_name) for file_name in args.files]

    try:
        videos = read_csv_files(file_paths)
    except FileNotFoundError as error:
        print(f"Error: file not found: {error.filename}", file=sys.stderr)
        return 1

    report_rows = report_builder(videos)
    columns = get_report_columns(args.report)

    print(format_table(report_rows, columns))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())