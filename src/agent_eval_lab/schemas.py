"""定义一条评测样例的数据结构。"""

from dataclasses import dataclass


@dataclass
class EvalCase:
    """一个问题及其参考答案和模拟回答。"""

    question: str
    expected: str
    actual: str
