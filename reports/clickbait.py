from models import VideoStat


REPORT_COLUMNS = ["title", "ctr", "retention_rate"]


def build_clickbait_report(videos: list[VideoStat]) -> list[dict[str, str | float]]:
    report_rows: list[dict[str, str | float]] = []

    for video in videos:
        if video.ctr > 15 and video.retention_rate < 40:
            report_rows.append(
                {
                    "title": video.title,
                    "ctr": video.ctr,
                    "retention_rate": video.retention_rate,
                }
            )

    return sorted(report_rows, key=lambda row: float(row["ctr"]), reverse=True)