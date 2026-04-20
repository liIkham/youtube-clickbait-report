from dataclasses import dataclass


@dataclass(frozen=True)
class VideoStat:
    title: str
    ctr: float
    retention_rate: float