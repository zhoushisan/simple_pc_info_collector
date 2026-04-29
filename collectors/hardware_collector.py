# -*- coding: utf-8 -*-
import platform
import psutil

from models import CollectItem


class HardwareCollector:
    def collect(self):
        items = []

        items.extend(self._cpu())
        items.extend(self._memory())
        items.extend(self._disk())

        return items

    def _cpu(self):
        items = []
        items.append(CollectItem("CPU信息", "处理器", platform.processor()))
        items.append(CollectItem("CPU信息", "逻辑核心数", psutil.cpu_count(logical=True)))
        items.append(CollectItem("CPU信息", "物理核心数", psutil.cpu_count(logical=False)))

        try:
            freq = psutil.cpu_freq()
            if freq:
                items.append(CollectItem("CPU信息", "当前频率", f"{freq.current:.2f} MHz"))
                items.append(CollectItem("CPU信息", "最大频率", f"{freq.max:.2f} MHz"))
        except Exception:
            pass

        try:
            items.append(CollectItem("CPU信息", "CPU使用率", f"{psutil.cpu_percent(interval=0.5)}%"))
        except Exception:
            pass

        return items

    def _memory(self):
        items = []
        mem = psutil.virtual_memory()
        swap = psutil.swap_memory()

        items.append(CollectItem("内存信息", "内存总量", self._gb(mem.total)))
        items.append(CollectItem("内存信息", "内存可用", self._gb(mem.available)))
        items.append(CollectItem("内存信息", "内存已用", self._gb(mem.used)))
        items.append(CollectItem("内存信息", "内存使用率", f"{mem.percent}%"))
        items.append(CollectItem("内存信息", "虚拟内存总量", self._gb(swap.total)))
        items.append(CollectItem("内存信息", "虚拟内存已用", self._gb(swap.used)))

        return items

    def _disk(self):
        items = []

        for part in psutil.disk_partitions(all=False):
            try:
                usage = psutil.disk_usage(part.mountpoint)
                value = (
                    f"总量 {self._gb(usage.total)}，"
                    f"已用 {self._gb(usage.used)}，"
                    f"可用 {self._gb(usage.free)}，"
                    f"使用率 {usage.percent}%"
                )
                detail = f"挂载点: {part.mountpoint}\n文件系统: {part.fstype}\n选项: {part.opts}"
                items.append(CollectItem("磁盘信息", part.device, value, detail))
            except Exception as e:
                items.append(CollectItem("磁盘信息", part.device, "读取失败", str(e)))

        return items

    def _gb(self, value):
        return f"{value / 1024 / 1024 / 1024:.2f} GB"
