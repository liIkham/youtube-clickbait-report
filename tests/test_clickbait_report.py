from models import VideoStat
from reports.clickbait import build_clickbait_report


def test_clickbait_report_filters_and_sorts_videos():
    videos = [
        VideoStat(title="Low CTR", ctr=10.0, retention_rate=30.0),
        VideoStat(title="High Retention", ctr=20.0, retention_rate=45.0),
        VideoStat(title="Good Clickbait", ctr=22.0, retention_rate=35.0),
        VideoStat(title="Best Clickbait", ctr=25.0, retention_rate=20.0),
    ]

    result = build_clickbait_report(videos)

    assert result == [
        {
            "title": "Best Clickbait",
            "ctr": 25.0,
            "retention_rate": 20.0,
        },
        {
            "title": "Good Clickbait",
            "ctr": 22.0,
            "retention_rate": 35.0,
        },
    ]


def test_clickbait_report_uses_strict_boundaries():
    videos = [
        VideoStat(title="CTR exactly 15", ctr=15.0, retention_rate=30.0),
        VideoStat(title="Retention exactly 40", ctr=20.0, retention_rate=40.0),
        VideoStat(title="Valid", ctr=15.1, retention_rate=39.9),
    ]

    result = build_clickbait_report(videos)

    assert result == [
        {
            "title": "Valid",
            "ctr": 15.1,
            "retention_rate": 39.9,
        }
    ]