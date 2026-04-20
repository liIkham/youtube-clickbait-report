from collections.abc import Callable

from models import VideoStat
from reports.clickbait import REPORT_COLUMNS, build_clickbait_report

ReportRow = dict[str, str | float]
ReportBuilder = Callable[[list[VideoStat]], list[ReportRow]]

REPORT_BUILDERS: dict[str, ReportBuilder] = {
    "clickbait": build_clickbait_report,
}

REPORT_COLUMNS_BY_NAME: dict[str, list[str]] = {
    "clickbait": REPORT_COLUMNS,
}


def get_report_builder(report_name: str) -> ReportBuilder | None:
    return REPORT_BUILDERS.get(report_name)


def get_report_columns(report_name: str) -> list[str]:
    return REPORT_COLUMNS_BY_NAME[report_name]