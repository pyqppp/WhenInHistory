import json
from dataclasses import dataclass


@dataclass
class HistoricalEvent:
    time: str
    events: list[str]


def load_data(filepath: str = "a1.json") -> list[HistoricalEvent]:
    with open(filepath, "r", encoding="utf-8") as f:
        raw = json.load(f)
    return [HistoricalEvent(time=item["时间"], events=item["事件列表"]) for item in raw]
