# -*- coding: utf-8 -*-
from datetime import datetime


def now_text() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def safe_time() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")
