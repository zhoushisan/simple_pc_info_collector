# -*- coding: utf-8 -*-
from models import CollectResult
from utils.time_utils import now_text

from collectors.basic_collector import BasicCollector
from collectors.os_collector import OsCollector
from collectors.hardware_collector import HardwareCollector
from collectors.network_collector import NetworkCollector
from collectors.software_collector import SoftwareCollector


class CollectorManager:
    def collect_all(self):
        result = CollectResult(collect_time=now_text())

        collectors = [
            BasicCollector(),
            OsCollector(),
            HardwareCollector(),
            NetworkCollector(),
            SoftwareCollector(),
        ]

        for collector in collectors:
            try:
                result.items.extend(collector.collect())
            except Exception as e:
                result.items.append(
                    self._error_item(collector.__class__.__name__, str(e))
                )

        return result

    def _error_item(self, name, detail):
        from models import CollectItem
        return CollectItem("采集异常", name, "采集失败", detail)
