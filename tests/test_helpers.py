import pytest
from tests.conftest import make_report, make_signal
from v99md.models import SkillPhase
from v99md.utils.helpers import filter_by_phase, format_report, skill_table, skilled_tokens, sort_by_score, top_elite


class TestFormatReport:
    def test_contains_symbol(self):
        r = make_report(symbol="V99")
        assert "V99" in format_report(r)

    def test_contains_phase(self):
        r = make_report(phase=SkillPhase.ELITE)
        assert "ELITE" in format_report(r)

    def test_contains_score(self):
        r = make_report(skill_score=85.0)
        assert "85.0" in format_report(r)

    def test_contains_v99_read(self):
        r = make_report(v99_read="v99.md: elite.")
        assert "v99.md" in format_report(r)

    def test_contains_signal_names(self):
        signals = [make_signal(name="operator_signal")]
        r = make_report(signals=signals)
        assert "operator_signal" in format_report(r)

    def test_triggered_marker(self):
        signals = [make_signal(triggered=True)]
        r = make_report(signals=signals)
        assert "+" in format_report(r)

    def test_not_triggered_marker(self):
        signals = [make_signal(triggered=False)]
        r = make_report(signals=signals)
        assert "-" in format_report(r)

    def test_returns_string(self):
        assert isinstance(format_report(make_report()), str)

    def test_multiline(self):
        r = make_report()
        assert "\n" in format_report(r)

    def test_raw_phase(self):
        r = make_report(phase=SkillPhase.RAW)
        assert "RAW" in format_report(r)


class TestFilterByPhase:
    def test_filter_elite(self):
        reports = [
            make_report(phase=SkillPhase.ELITE),
            make_report(phase=SkillPhase.RAW),
            make_report(phase=SkillPhase.ELITE),
        ]
        result = filter_by_phase(reports, SkillPhase.ELITE)
        assert len(result) == 2

    def test_filter_raw(self):
        reports = [make_report(phase=SkillPhase.RAW), make_report(phase=SkillPhase.ELITE)]
        result = filter_by_phase(reports, SkillPhase.RAW)
        assert len(result) == 1

    def test_filter_empty(self):
        result = filter_by_phase([], SkillPhase.ELITE)
        assert result == []

    def test_filter_no_match(self):
        reports = [make_report(phase=SkillPhase.RAW)]
        result = filter_by_phase(reports, SkillPhase.ELITE)
        assert result == []

    def test_filter_all_match(self):
        reports = [make_report(phase=SkillPhase.SKILLED) for _ in range(3)]
        result = filter_by_phase(reports, SkillPhase.SKILLED)
        assert len(result) == 3

    def test_filter_basic(self):
        reports = [make_report(phase=SkillPhase.BASIC), make_report(phase=SkillPhase.ELITE)]
        result = filter_by_phase(reports, SkillPhase.BASIC)
        assert all(r.phase == SkillPhase.BASIC for r in result)


class TestSkilledTokens:
    def test_returns_skilled_and_elite(self):
        reports = [
            make_report(phase=SkillPhase.ELITE),
            make_report(phase=SkillPhase.SKILLED),
            make_report(phase=SkillPhase.BASIC),
            make_report(phase=SkillPhase.RAW),
        ]
        result = skilled_tokens(reports)
        assert len(result) == 2

    def test_empty(self):
        assert skilled_tokens([]) == []

    def test_all_raw(self):
        reports = [make_report(phase=SkillPhase.RAW) for _ in range(3)]
        assert skilled_tokens(reports) == []

    def test_all_elite(self):
        reports = [make_report(phase=SkillPhase.ELITE) for _ in range(3)]
        assert len(skilled_tokens(reports)) == 3

    def test_is_skilled_property_used(self):
        r = make_report(phase=SkillPhase.SKILLED)
        assert r.is_skilled is True
        result = skilled_tokens([r])
        assert len(result) == 1


class TestSortByScore:
    def test_descending_default(self):
        reports = [make_report(skill_score=50.0), make_report(skill_score=90.0), make_report(skill_score=70.0)]
        result = sort_by_score(reports)
        assert result[0].skill_score == 90.0
        assert result[-1].skill_score == 50.0

    def test_ascending(self):
        reports = [make_report(skill_score=50.0), make_report(skill_score=90.0)]
        result = sort_by_score(reports, descending=False)
        assert result[0].skill_score == 50.0

    def test_empty(self):
        assert sort_by_score([]) == []

    def test_single_item(self):
        r = make_report(skill_score=75.0)
        result = sort_by_score([r])
        assert result[0].skill_score == 75.0

    def test_does_not_mutate_original(self):
        reports = [make_report(skill_score=50.0), make_report(skill_score=90.0)]
        original_order = [r.skill_score for r in reports]
        sort_by_score(reports)
        assert [r.skill_score for r in reports] == original_order


class TestSkillTable:
    def test_contains_header(self):
        reports = [make_report()]
        t = skill_table(reports)
        assert "SYMBOL" in t
        assert "PHASE" in t
        assert "SCORE" in t

    def test_contains_symbol(self):
        reports = [make_report(symbol="V99")]
        assert "V99" in skill_table(reports)

    def test_separator_present(self):
        reports = [make_report()]
        assert "---" in skill_table(reports)

    def test_empty_list(self):
        t = skill_table([])
        assert "SYMBOL" in t

    def test_multiple_rows(self):
        reports = [make_report(symbol="AAA"), make_report(symbol="BBB")]
        t = skill_table(reports)
        assert "AAA" in t
        assert "BBB" in t

    def test_returns_string(self):
        assert isinstance(skill_table([make_report()]), str)


class TestTopElite:
    def test_returns_top_n(self):
        reports = [
            make_report(phase=SkillPhase.ELITE, skill_score=90.0),
            make_report(phase=SkillPhase.SKILLED, skill_score=80.0),
            make_report(phase=SkillPhase.ELITE, skill_score=70.0),
            make_report(phase=SkillPhase.RAW, skill_score=20.0),
        ]
        result = top_elite(reports, n=2)
        assert len(result) == 2

    def test_excludes_non_skilled(self):
        reports = [
            make_report(phase=SkillPhase.RAW, skill_score=99.0),
            make_report(phase=SkillPhase.ELITE, skill_score=60.0),
        ]
        result = top_elite(reports, n=3)
        assert all(r.is_skilled for r in result)

    def test_empty(self):
        assert top_elite([]) == []

    def test_default_n_is_3(self):
        reports = [make_report(phase=SkillPhase.ELITE, skill_score=float(i)) for i in range(10)]
        result = top_elite(reports)
        assert len(result) == 3

    def test_sorted_descending(self):
        reports = [
            make_report(phase=SkillPhase.ELITE, skill_score=60.0),
            make_report(phase=SkillPhase.ELITE, skill_score=90.0),
            make_report(phase=SkillPhase.ELITE, skill_score=75.0),
        ]
        result = top_elite(reports, n=3)
        assert result[0].skill_score == 90.0
