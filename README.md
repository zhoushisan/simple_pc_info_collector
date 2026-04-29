# Simple PC Info Collector

只采集以下信息的 Windows 本机信息采集工具：

- 计算机基础信息
- 操作系统信息
- CPU / 内存 / 磁盘 / 网络信息
- 已安装软件

带 Tkinter 图形界面，支持导出 JSON / TXT / HTML。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 运行

```bash
python main.py
```

## 打包 EXE

```bash
pip install pyinstaller
pyinstaller -F -w main.py --name SimplePcInfoCollector
```
