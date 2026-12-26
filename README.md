# Agent Evaluation Lab

一个轻量的 AI Agent 评测练习项目。第一阶段使用本地模拟回答，演示如何用 Exact Match 判断回答是否与参考答案完全一致。

## 当前能做什么

页面读取 `data/sample_cases.json`，逐条比较参考答案和模拟回答，展示判定、样例数、完全匹配数和匹配率。所有回答都已写在文件中，没有调用模型，也不需要 API Key。

Exact Match 的规则是 `expected == actual`。例如，`"ORDER BY"` 和 `"order by"` 在这个指标下不匹配。它可以检查严格的输出格式，但无法判断两种表达是否语义等价。

**匹配率 = 完全匹配的样例数 ÷ 样例总数**。初始样例中有 2 条匹配、2 条未匹配，页面应显示 50.0%。这只是演示数据，不能用来推断模型能力。

## 从零运行

准备 Python 3.11 或更高版本。打开终端，进入包含 `pyproject.toml` 的项目根目录。首次安装需要联网。

### Windows PowerShell

```powershell
python --version
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1
```

这些命令直接调用虚拟环境中的 Python，无需激活脚本。`-e` 表示以可编辑模式安装项目，修改 `src` 下的 Python 代码后无需重新安装。`[dev]` 会额外安装测试工具 pytest。

### macOS 或 Linux

```bash
python3 --version
python3 -m venv .venv
.venv/bin/python -m pip install -e ".[dev]"
.venv/bin/python -m pytest -q
.venv/bin/python -m streamlit run app.py --server.address 127.0.0.1
```

启动后打开终端显示的本地地址，通常是 [http://127.0.0.1:8501](http://127.0.0.1:8501)。按 `Ctrl+C` 停止服务。下次启动只需重新执行最后一条命令。

## 怎样读代码

| 路径 | 职责 |
| --- | --- |
| `data/sample_cases.json` | 保存样例。每条记录的三个字段都使用字符串，包括数字答案。 |
| `src/agent_eval_lab/schemas.py` | 用数据类 `EvalCase` 表示问题、参考答案和模拟回答。 |
| `src/agent_eval_lab/sample_data.py` | 读取 JSON，用 `EvalCase(**item)` 将字典中的字段按名称传给数据类。 |
| `src/agent_eval_lab/metrics.py` | 比较两个字符串，返回布尔值。 |
| `tests/test_metrics.py` | 用断言验证相同、不同、大小写、尾随空格和标点五种情况。 |
| `app.py` | 串起加载、比较、计数和页面展示。 |
| `pyproject.toml` | 声明 Python 版本、依赖、包目录和 pytest 配置。 |

## 第一个练习

先预测结果，再把第二条样例的 `actual` 从 `"order by"` 改成 `"ORDER BY"`。保存 JSON 后，在页面按 `R` 重新运行。观察哪一行变了，匹配率是否符合你的预测，再运行 pytest。想一想，为什么改动样例会影响页面，却不会改变指标单元测试的结果？

## 配置与后续计划

`.env.example` 仅预留一个空变量。当前程序不会读取环境文件，无需复制模板。后续接入模型时，请将真实密钥保留在本地，避免写入代码、样例或测试文件。

后续各阶段的目标和验收方式见 [开发路线图](docs/ROADMAP.md)。
