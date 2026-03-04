import pytest
from tests.conftest import make_report, make_signal, make_token
from v99md.models import SkillPhase, SkillReport, SkillSignal, SkillToken


class TestSkillPhase:
    def test_raw_value(self):
        assert SkillPhase.RAW == "RAW"

    def test_basic_value(self):
        assert SkillPhase.BASIC == "BASIC"

    def test_skilled_value(self):
        assert SkillPhase.SKILLED == "SKILLED"

    def test_elite_value(self):
        assert SkillPhase.ELITE == "ELITE"

    def test_phase_is_str(self):
        assert isinstance(SkillPhase.ELITE, str)

    def test_all_phases_count(self):
        assert len(SkillPhase) == 4

    def test_phase_inequality(self):
        assert SkillPhase.RAW != SkillPhase.ELITE

    def test_phase_in_list(self):
        assert SkillPhase.SKILLED in [SkillPhase.SKILLED, SkillPhase.ELITE]


class TestSkillToken:
    def test_token_creation(self):
        t = make_token()
        assert t.symbol == "V99"

    def test_token_mint_stored(self):
        t = make_token(token_mint="AbcXyz")
        assert t.token_mint == "AbcXyz"

    def test_wallet_age_stored(self):
        t = make_token(wallet_age_days=500.0)
        assert t.wallet_age_days == 500.0

    def test_prior_success_stored(self):
        t = make_token(prior_success_count=3)
        assert t.prior_success_count == 3

    def test_contract_complexity_stored(self):
        t = make_token(contract_complexity_score=80.0)
        assert t.contract_complexity_score == 80.0

    def test_deploy_timing_stored(self):
        t = make_token(deploy_timing_score=75.0)
        assert t.deploy_timing_score == 75.0

    def test_lp_strategy_stored(self):
        t = make_token(lp_strategy_score=82.0)
        assert t.lp_strategy_score == 82.0

    def test_community_build_rate_stored(self):
        t = make_token(community_build_rate=20.0)
        assert t.community_build_rate == 20.0

    def test_response_time_stored(self):
        t = make_token(response_time_hours=2.0)
        assert t.response_time_hours == 2.0

    def test_cross_chain_stored(self):
        t = make_token(cross_chain_presence=3)
        assert t.cross_chain_presence == 3

    def test_zero_prior_success(self):
        t = make_token(prior_success_count=0)
        assert t.prior_success_count == 0

    def test_zero_cross_chain(self):
        t = make_token(cross_chain_presence=0)
        assert t.cross_chain_presence == 0

    def test_high_response_time(self):
        t = make_token(response_time_hours=72.0)
        assert t.response_time_hours == 72.0

    def test_new_wallet(self):
        t = make_token(wallet_age_days=1.0)
        assert t.wallet_age_days == 1.0


class TestSkillSignal:
    def test_signal_creation(self):
        s = make_signal()
        assert s.name == "operator_signal"

    def test_weight_stored(self):
        s = make_signal(weight=0.30)
        assert s.weight == 0.30

    def test_triggered_true(self):
        s = make_signal(triggered=True)
        assert s.triggered is True

    def test_triggered_false(self):
        s = make_signal(triggered=False)
        assert s.triggered is False

    def test_score_stored(self):
        s = make_signal(score=77.0)
        assert s.score == 77.0

    def test_raw_defaults_empty(self):
        s = SkillSignal(name="x", weight=0.35, triggered=True, score=80.0)
        assert s.raw == {}

    def test_raw_stored(self):
        s = make_signal(raw={"wallet_age_days": 365})
        assert s.raw["wallet_age_days"] == 365


class TestSkillReport:
    def test_report_creation(self):
        r = make_report()
        assert r.symbol == "V99"

    def test_phase_stored(self):
        r = make_report(phase=SkillPhase.SKILLED)
        assert r.phase == SkillPhase.SKILLED

    def test_skill_score_stored(self):
        r = make_report(skill_score=79.5)
        assert r.skill_score == 79.5

    def test_is_skilled_true_for_elite(self):
        r = make_report(phase=SkillPhase.ELITE)
        assert r.is_skilled is True

    def test_is_skilled_true_for_skilled(self):
        r = make_report(phase=SkillPhase.SKILLED)
        assert r.is_skilled is True

    def test_is_skilled_false_for_basic(self):
        r = make_report(phase=SkillPhase.BASIC)
        assert r.is_skilled is False

    def test_is_skilled_false_for_raw(self):
        r = make_report(phase=SkillPhase.RAW)
        assert r.is_skilled is False

    def test_triggered_count_all(self):
        signals = [make_signal(triggered=True) for _ in range(4)]
        r = make_report(signals=signals)
        assert r.triggered_count == 4

    def test_triggered_count_none(self):
        signals = [make_signal(triggered=False) for _ in range(4)]
        r = make_report(signals=signals)
        assert r.triggered_count == 0

    def test_triggered_count_partial(self):
        signals = [make_signal(triggered=True), make_signal(triggered=False), make_signal(triggered=True)]
        r = make_report(signals=signals)
        assert r.triggered_count == 2

    def test_v99_read_stored(self):
        r = make_report(v99_read="v99.md: elite.")
        assert "v99.md" in r.v99_read

    def test_signals_list_stored(self):
        signals = [make_signal()]
        r = make_report(signals=signals)
        assert len(r.signals) == 1
