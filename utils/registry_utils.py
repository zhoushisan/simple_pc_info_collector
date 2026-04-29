# -*- coding: utf-8 -*-
import winreg


def enum_uninstall_software():
    """
    枚举 Windows 卸载注册表中的已安装软件。
    同时读取 64 位和 32 位视图。
    """
    result = []
    locations = [
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall", winreg.KEY_WOW64_64KEY),
        (winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall", winreg.KEY_WOW64_32KEY),
        (winreg.HKEY_CURRENT_USER, r"SOFTWARE\Microsoft\Windows\CurrentVersion\Uninstall", 0),
    ]

    seen = set()

    for root, path, view_flag in locations:
        try:
            with winreg.OpenKey(root, path, 0, winreg.KEY_READ | view_flag) as uninstall_key:
                sub_count = winreg.QueryInfoKey(uninstall_key)[0]

                for i in range(sub_count):
                    try:
                        sub_name = winreg.EnumKey(uninstall_key, i)
                        with winreg.OpenKey(uninstall_key, sub_name, 0, winreg.KEY_READ | view_flag) as app_key:
                            app = _read_app_info(app_key)
                            if not app.get("DisplayName"):
                                continue

                            unique_key = (
                                app.get("DisplayName", ""),
                                app.get("DisplayVersion", ""),
                                app.get("Publisher", "")
                            )
                            if unique_key in seen:
                                continue

                            seen.add(unique_key)
                            result.append(app)
                    except OSError:
                        continue
        except OSError:
            continue

    result.sort(key=lambda x: str(x.get("DisplayName", "")).lower())
    return result


def _read_app_info(key):
    fields = [
        "DisplayName",
        "DisplayVersion",
        "Publisher",
        "InstallLocation",
        "InstallDate",
        "UninstallString",
        "DisplayIcon",
        "EstimatedSize",
    ]

    data = {}
    for field in fields:
        try:
            value, _ = winreg.QueryValueEx(key, field)
            data[field] = value
        except OSError:
            data[field] = ""

    if data.get("EstimatedSize"):
        try:
            size_kb = int(data["EstimatedSize"])
            data["EstimatedSizeText"] = f"{size_kb / 1024:.2f} MB"
        except Exception:
            data["EstimatedSizeText"] = str(data["EstimatedSize"])
    else:
        data["EstimatedSizeText"] = ""

    return data
