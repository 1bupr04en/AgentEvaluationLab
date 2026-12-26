"""用 Streamlit 展示本地样例的 Exact Match 结果。"""

from pathlib import Path

import streamlit as st

from agent_eval_lab.metrics import exact_match
from agent_eval_lab.sample_data import load_sample_cases

SAMPLE_FILE = Path(__file__).parent / "data" / "sample_cases.json"


def main() -> None:
    st.set_page_config(page_title="Agent Evaluation Lab")
    st.title("Agent Evaluation Lab")
    st.caption("本地模拟评测 · 所有回答均来自样例文件，未调用大模型。")

    cases = load_sample_cases(SAMPLE_FILE)
    if not cases:
        st.info("暂无样例，请在 data/sample_cases.json 中添加数据。")
        return

    rows = []
    matched_count = 0
    for case in cases:
        matched = exact_match(case.expected, case.actual)
        if matched:
            matched_count += 1
        rows.append(
            {
                "问题": case.question,
                "参考答案": case.expected,
                "模拟回答": case.actual,
                "判定": "匹配" if matched else "未匹配",
            }
        )

    total_col, matched_col, rate_col = st.columns(3)
    total_col.metric("样例数", len(cases))
    matched_col.metric("完全匹配数", matched_count)
    rate_col.metric("匹配率", f"{matched_count / len(cases):.1%}")

    st.subheader("逐条结果")
    st.dataframe(rows, hide_index=True)
    st.caption(
        "Exact Match 只比较文字是否完全一致。大小写、空格或标点不同都会判为未匹配。"
    )


if __name__ == "__main__":
    main()
