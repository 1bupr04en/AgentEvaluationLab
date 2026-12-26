"""从本地 JSON 文件读取模拟评测样例。"""

import json
from pathlib import Path

from .schemas import EvalCase


def load_sample_cases(path: Path) -> list[EvalCase]:
    """将 JSON 数组中的每个对象转换为一条 EvalCase。"""
    with path.open(encoding="utf-8") as file:
        items = json.load(file)
    return [EvalCase(**item) for item in items]
