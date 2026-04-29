# -*- coding: utf-8 -*-
from dataclasses import dataclass, field, asdict
from typing import Any, List


@dataclass
class CollectItem:
    category: str
    name: str
    value: Any
    detail: str = ""


@dataclass
class CollectResult:
    collect_time: str
    items: List[CollectItem] = field(default_factory=list)

    def to_dict(self):
        return asdict(self)
