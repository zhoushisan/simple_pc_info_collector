# -*- coding: utf-8 -*-
from models import CollectItem
from utils.registry_utils import enum_uninstall_software


class SoftwareCollector:
    def collect(self):
        items = []
        software_list = enum_uninstall_software()

        items.append(CollectItem("已安装软件", "软件数量", len(software_list)))

        for app in software_list:
            name = app.get("DisplayName", "")
            version = app.get("DisplayVersion", "")
            publisher = app.get("Publisher", "")
            size_text = app.get("EstimatedSizeText", "")
            install_date = app.get("InstallDate", "")

            value_parts = []
            if version:
                value_parts.append(f"版本: {version}")
            if publisher:
                value_parts.append(f"发布者: {publisher}")
            if size_text:
                value_parts.append(f"大小: {size_text}")
            if install_date:
                value_parts.append(f"安装日期: {install_date}")

            detail = (
                f"安装位置: {app.get('InstallLocation', '')}\n"
                f"卸载命令: {app.get('UninstallString', '')}\n"
                f"图标路径: {app.get('DisplayIcon', '')}"
            )

            items.append(CollectItem("已安装软件", name, "；".join(value_parts), detail))

        return items
