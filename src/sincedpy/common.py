from __future__ import annotations

import datetime
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, runtime_checkable

from platformdirs import user_data_dir


@dataclass(frozen=True)
class Context:
    record_dir_path: Path
    spelling_distance = 2
    spelling_distance_min_word_len = 8

    @property
    def records_path(self) -> Path:
        return self.record_dir_path / "data.json"

    @property
    def history_path(self) -> Path:
        return self.record_dir_path / "history.json"

    @classmethod
    def production(cls) -> Context:
        return cls(Path(user_data_dir("SincedPy")))

    @classmethod
    def development(cls) -> Context:
        return cls(Path(__file__).parents[2] / "records")


_ctx: Context | None = None


def get_ctx() -> Context:
    global _ctx
    if _ctx is None:
        _ctx = Context.production()
    return _ctx


@runtime_checkable
class TimeProvider(Protocol):
    def __call__(self) -> datetime.datetime: ...


def utc_now():
    return datetime.datetime.now(tz=datetime.UTC)
