import pytest
from tests.conftest import make_signal
from v99md.models import SkillPhase
from v99md.scorer import classify_phase, compute_skill_score, get_v99_read, triggered_count


class TestComputeSkillScore:
    def test_single_signal(self):
        s = [make_signal(weight=1.0, score=80.0)]
        assert compute_skill_score(s) == 80.0

    def test_two_signals(self):
        s = [make_signal(weight=0.6, score=80.0), make_signal(weight=0.4, score=60.0)]
        assert compute_skill_score(s) == pytest.approx(72.0, abs=0.2)

    def test_all_four_signals(self):
        s = [
            make_signal(weight=0.35, score=90.0),
            make_signal(weight=0.30, score=80.0),
            make_signal(weight=0.20, score=70.0),
            make_signal(weight=0.15, score=60.0),
        ]
        result = compute_skill_score(s)
        expected = 90 * 0.35 + 80 * 0.30 + 70 * 0.20 + 60 * 0.15
        assert result == pytest.approx(expected, abs=0.2)

    def test_zero_scores(self):
        s = [make_signal(weight=0.5, score=0.0), make_signal(weight=0.5, score=0.0)]
        assert compute_skill_score(s) == 0.0

    def test_perfect_scores(self):
        s = [make_signal(weight=0.5, score=100.0), make_signal(weight=0.5, score=100.0)]
        assert compute_skill_score(s) == 100.0

    def test_returns_float(self):
        s = [make_signal()]
        assert isinstance(compute_skill_score(s), float)

    def test_rounded_to_one_decimal(self):
        s = [make_signal(weight=0.35, score=33.333), make_signal(weight=0.65, score=66.666)]
        result = compute_skill_score(s)
        assert result == round(result, 1)


class TestClassifyPhase:
    def test_elite_at_76(self):
        assert classify_phase(76.0) == SkillPhase.ELITE

    def test_elite_at_100(self):
        assert classify_phase(100.0) == SkillPhase.ELITE

    def test_skilled_at_51(self):
        assert classify_phase(51.0) == SkillPhase.SKILLED

    def test_skilled_at_75(self):
        assert classify_phase(75.9) == SkillPhase.SKILLED

    def test_basic_at_26(self):
        assert classify_phase(26.0) == SkillPhase.BASIC

    def test_basic_at_50(self):
        assert classify_phase(50.9) == SkillPhase.BASIC

    def test_raw_at_25(self):
        assert classify_phase(25.9) == SkillPhase.RAW

    def test_raw_at_zero(self):
        assert classify_phase(0.0) == SkillPhase.RAW

    def test_boundary_elite(self):
        assert classify_phase(75.9) == SkillPhase.SKILLED
        assert classify_phase(76.0) == SkillPhase.ELITE

    def test_boundary_skilled(self):
        assert classify_phase(50.9) == SkillPhase.BASIC
        assert classify_phase(51.0) == SkillPhase.SKILLED

    def test_boundary_basic(self):
        assert classify_phase(25.9) == SkillPhase.RAW
        assert classify_phase(26.0) == SkillPhase.BASIC


class TestGetV99Read:
    def test_raw_read(self):
        r = get_v99_read(SkillPhase.RAW)
        assert "no skill" in r or "first-timer" in r

    def test_basic_read(self):
        r = get_v99_read(SkillPhase.BASIC)
        assert "basic" in r or "limited" in r

    def test_skilled_read(self):
        r = get_v99_read(SkillPhase.SKILLED)
        assert "skilled" in r or "consistent" in r

    def test_elite_read(self):
        r = get_v99_read(SkillPhase.ELITE)
        assert "elite" in r or "high-skill" in r

    def test_all_reads_contain_v99(self):
        for phase in SkillPhase:
            assert "v99.md" in get_v99_read(phase)

    def test_returns_string(self):
        assert isinstance(get_v99_read(SkillPhase.ELITE), str)

    def test_all_phases_have_read(self):
        for phase in SkillPhase:
            r = get_v99_read(phase)
            assert r and len(r) > 0


class TestTriggeredCount:
    def test_all_triggered(self):
        signals = [make_signal(triggered=True) for _ in range(4)]
        assert triggered_count(signals) == 4

    def test_none_triggered(self):
        signals = [make_signal(triggered=False) for _ in range(4)]
        assert triggered_count(signals) == 0

    def test_partial(self):
        signals = [make_signal(triggered=True), make_signal(triggered=False)]
        assert triggered_count(signals) == 1

    def test_empty(self):
        assert triggered_count([]) == 0

    def test_returns_int(self):
        assert isinstance(triggered_count([make_signal()]), int)
