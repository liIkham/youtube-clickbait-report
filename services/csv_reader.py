import csv
from pathlib import Path

from models import VideoStat


def read_csv_file(file_path: Path) -> list[VideoStat]:
    videos: list[VideoStat] = []

    with file_path.open("r", encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            video = VideoStat(
                title=row["title"],
                ctr=float(row["ctr"]),
                retention_rate=float(row["retention_rate"]),
            )
            videos.append(video)

    return videos


def read_csv_files(file_paths: list[Path]) -> list[VideoStat]:
    videos: list[VideoStat] = []

    for file_path in file_paths:
        videos.extend(read_csv_file(file_path))

    return videos