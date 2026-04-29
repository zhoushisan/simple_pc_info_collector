# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import threading

from collectors.collector_manager import CollectorManager
from exporters.json_exporter import export_json
from exporters.txt_exporter import export_txt
from exporters.html_exporter import export_html
from utils.time_utils import safe_time


class PcInfoCollectorApp:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("计算机信息采集工具")
        self.root.geometry("1100x720")
        self.root.minsize(950, 600)

        self.result = None
        self.manager = CollectorManager()

        self._build_ui()

    def run(self):
        self.root.mainloop()

    def _build_ui(self):
        top = ttk.Frame(self.root, padding=10)
        top.pack(side=tk.TOP, fill=tk.X)

        title = ttk.Label(top, text="计算机信息采集工具", font=("Microsoft YaHei UI", 16, "bold"))
        title.pack(side=tk.LEFT)

        ttk.Button(top, text="开始采集", command=self.start_collect).pack(side=tk.RIGHT, padx=4)
        ttk.Button(top, text="导出 HTML", command=lambda: self.export("html")).pack(side=tk.RIGHT, padx=4)
        ttk.Button(top, text="导出 TXT", command=lambda: self.export("txt")).pack(side=tk.RIGHT, padx=4)
        ttk.Button(top, text="导出 JSON", command=lambda: self.export("json")).pack(side=tk.RIGHT, padx=4)

        body = ttk.PanedWindow(self.root, orient=tk.HORIZONTAL)
        body.pack(fill=tk.BOTH, expand=True, padx=10, pady=8)

        left = ttk.Frame(body)
        right = ttk.Frame(body)
        body.add(left, weight=3)
        body.add(right, weight=2)

        columns = ("category", "name", "value")
        self.tree = ttk.Treeview(left, columns=columns, show="headings")
        self.tree.heading("category", text="分类")
        self.tree.heading("name", text="名称")
        self.tree.heading("value", text="值")
        self.tree.column("category", width=140)
        self.tree.column("name", width=220)
        self.tree.column("value", width=480)

        yscroll = ttk.Scrollbar(left, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=yscroll.set)

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        yscroll.pack(side=tk.RIGHT, fill=tk.Y)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        ttk.Label(right, text="详细信息", font=("Microsoft YaHei UI", 11, "bold")).pack(anchor="w")
        self.detail_text = tk.Text(right, wrap="word")
        self.detail_text.pack(fill=tk.BOTH, expand=True, pady=(6, 0))

        self.status_var = tk.StringVar(value="就绪")
        ttk.Label(self.root, textvariable=self.status_var, anchor="w", padding=(10, 4)).pack(side=tk.BOTTOM, fill=tk.X)

    def start_collect(self):
        self._clear()
        self.status_var.set("正在采集，请稍候...")
        threading.Thread(target=self._collect_worker, daemon=True).start()

    def _collect_worker(self):
        try:
            result = self.manager.collect_all()
            self.root.after(0, lambda: self._show_result(result))
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("采集失败", str(e)))
            self.root.after(0, lambda: self.status_var.set("采集失败"))

    def _show_result(self, result):
        self.result = result
        self._clear()

        for item in result.items:
            self.tree.insert("", tk.END, values=(item.category, item.name, item.value))

        self.status_var.set(f"采集完成：{result.collect_time}，共 {len(result.items)} 条")

    def _clear(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.detail_text.delete("1.0", tk.END)

    def on_select(self, event):
        if not self.result:
            return

        selected = self.tree.selection()
        if not selected:
            return

        values = self.tree.item(selected[0], "values")
        category, name, value = values

        for item in self.result.items:
            if str(item.category) == str(category) and str(item.name) == str(name):
                text = (
                    f"分类：{item.category}\n"
                    f"名称：{item.name}\n"
                    f"值：{item.value}\n\n"
                    f"详情：\n{item.detail or ''}"
                )
                self.detail_text.delete("1.0", tk.END)
                self.detail_text.insert(tk.END, text)
                return

    def export(self, fmt):
        if not self.result:
            messagebox.showwarning("提示", "请先执行采集")
            return

        default_name = f"pc_info_{safe_time()}.{fmt}"
        path = filedialog.asksaveasfilename(
            title="导出采集结果",
            defaultextension=f".{fmt}",
            initialfile=default_name,
            filetypes=[(f"{fmt.upper()} 文件", f"*.{fmt}"), ("所有文件", "*.*")]
        )

        if not path:
            return

        path = Path(path)

        try:
            if fmt == "json":
                export_json(self.result, path)
            elif fmt == "txt":
                export_txt(self.result, path)
            elif fmt == "html":
                export_html(self.result, path)
            else:
                raise ValueError(fmt)

            self.status_var.set(f"已导出：{path}")
            messagebox.showinfo("导出成功", str(path))
        except Exception as e:
            messagebox.showerror("导出失败", str(e))
