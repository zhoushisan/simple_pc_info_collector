# -*- coding: utf-8 -*-
import platform
import subprocess

from models import CollectItem


class OsCollector:
    def collect(self):
        items = []

        items.append(CollectItem("操作系统信息", "系统名称", platform.system()))
        items.append(CollectItem("操作系统信息", "系统版本", platform.version()))
        items.append(CollectItem("操作系统信息", "系统发行信息", platform.release()))
        items.append(CollectItem("操作系统信息", "完整系统描述", platform.platform()))
        items.append(CollectItem("操作系统信息", "Python位数", platform.architecture()[0]))

        caption, build, install_date = self._wmic_os_info()
        if caption:
            items.append(CollectItem("操作系统信息", "Windows名称", caption))
        if build:
            items.append(CollectItem("操作系统信息", "Windows Build", build))
        if install_date:
            items.append(CollectItem("操作系统信息", "系统安装时间", install_date))

        return items

    def _wmic_os_info(self):
        try:
            completed = subprocess.run(
                ["wmic", "os", "get", "Caption,BuildNumber,InstallDate", "/value"],
                capture_output=True,
                text=True,
                encoding="gbk",
                errors="ignore",
                creationflags=0x08000000
            )
            data = {}
            for line in completed.stdout.splitlines():
                if "=" in line:
                    k, v = line.split("=", 1)
                    data[k.strip()] = v.strip()

            return (
                data.get("Caption", ""),
                data.get("BuildNumber", ""),
                self._format_wmic_time(data.get("InstallDate", ""))
            )
        except Exception:
            return "", "", ""

    def _format_wmic_time(self, text):
        if not text or len(text) < 14:
            return text
        return f"{text[0:4]}-{text[4:6]}-{text[6:8]} {text[8:10]}:{text[10:12]}:{text[12:14]}"
