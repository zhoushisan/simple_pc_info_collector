# -*- coding: utf-8 -*-
import socket
import psutil

from models import CollectItem


class NetworkCollector:
    def collect(self):
        items = []

        try:
            hostname = socket.gethostname()
            ips = socket.gethostbyname_ex(hostname)[2]
            items.append(CollectItem("网络信息", "主机名", hostname))
            items.append(CollectItem("网络信息", "本机IP", ", ".join(ips)))
        except Exception as e:
            items.append(CollectItem("网络信息", "本机IP", "读取失败", str(e)))

        for nic_name, addrs in psutil.net_if_addrs().items():
            ip_list = []
            mac_list = []
            mask_list = []

            for addr in addrs:
                if addr.family == socket.AF_INET:
                    ip_list.append(addr.address)
                    if addr.netmask:
                        mask_list.append(addr.netmask)
                elif "AF_LINK" in str(addr.family) or str(addr.family) == "-1":
                    if addr.address:
                        mac_list.append(addr.address)

            value = f"IP: {', '.join(ip_list) or '-'}; MAC: {', '.join(mac_list) or '-'}"
            detail = f"子网掩码: {', '.join(mask_list) or '-'}"
            items.append(CollectItem("网络信息", nic_name, value, detail))

        try:
            stats = psutil.net_if_stats()
            for nic_name, stat in stats.items():
                value = f"启用: {stat.isup}; 速率: {stat.speed} Mbps; MTU: {stat.mtu}"
                items.append(CollectItem("网卡状态", nic_name, value))
        except Exception:
            pass

        return items
