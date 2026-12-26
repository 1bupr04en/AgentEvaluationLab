"""评测指标。"""


def exact_match(expected: str, actual: str) -> bool:
    """两个字符串完全一致时返回 True，区分大小写、空白和标点。"""
    return expected == actual
