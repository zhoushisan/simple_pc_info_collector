# -*- coding: utf-8 -*-
import os
import socket
import getpass
import uuid
import platform

from models import CollectItem


class BasicCollector:
    def collect(self):
        items = []

        items.append(CollectItem("计算机基础信息", "计算机名", socket.gethostname()))
        items.append(CollectItem("计算机基础信息", "当前用户", getpass.getuser()))
        items.append(CollectItem("计算机基础信息", "用户域", os.environ.get("USERDOMAIN", "")))
        items.append(CollectItem("计算机基础信息", "用户配置目录", os.environ.get("USERPROFILE", "")))
        items.append(CollectItem("计算机基础信息", "系统盘", os.environ.get("SystemDrive", "")))
        items.append(CollectItem("计算机基础信息", "主机架构", platform.machine()))
        items.append(CollectItem("计算机基础信息", "MAC标识", hex(uuid.getnode())))

        return items
