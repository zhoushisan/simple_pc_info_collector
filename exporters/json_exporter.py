# -*- coding: utf-8 -*-
import json


def export_json(result, path):
    path.write_text(
        json.dumps(result.to_dict(), ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
