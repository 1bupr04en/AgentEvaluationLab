"""验证 Exact Match 的严格比较规则。"""

from agent_eval_lab.metrics import exact_match


def test_identical_answers_match():
    assert exact_match("北京", "北京") is True


def test_different_answers_do_not_match():
    assert exact_match("5", "6") is False


def test_case_matters():
    assert exact_match("ORDER BY", "order by") is False


def test_trailing_space_matters():
    assert exact_match("len", "len ") is False


def test_punctuation_matters():
    assert exact_match("北京", "北京。") is False
