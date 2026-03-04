import pytest
from tests.conftest import make_token
from v99md.signals import contract_signal, growth_signal, operator_signal, presence_signal


class TestOperatorSignal:
    def test_returns_signal(self, elite_token):
        s = operator_signal(elite_token)
        assert s.name == "operator_signal"

    def test_weight(self, elite_token):
        s = operator_signal(elite_token)
        assert s.weight == 0.35

    def test_triggered_elite(self, elite_token):
        s = operator_signal(elite_token)
        assert s.triggered is True

    def test_not_triggered_raw(self, raw_token):
        s = operator_signal(raw_token)
        assert s.triggered is False

    def test_score_range(self, elite_token):
        s = operator_signal(elite_token)
        assert 0 <= s.score <= 100

    def test_triggered_requires_age(self):
        t = make_token(wallet_age_days=90.0, prior_success_count=3)
        s = operator_signal(t)
        assert s.triggered is False

    def test_triggered_requires_success(self):
        t = make_token(wallet_age_days=365.0, prior_success_count=0)
        s = operator_signal(t)
        assert s.triggered is False

    def test_score_new_wallet(self):
        t = make_token(wallet_age_days=1.0, prior_success_count=0)
        s = operator_signal(t)
        assert s.score < 5

    def test_score_veteran_wallet(self):
        t = make_token(wallet_age_days=730.0, prior_success_count=5)
        s = operator_signal(t)
        assert s.score > 70

    def test_raw_keys(self, elite_token):
        s = operator_signal(elite_token)
        assert "wallet_age_days" in s.raw
        assert "prior_success" in s.raw

    def test_score_capped_at_100(self):
        t = make_token(wallet_age_days=9999.0, prior_success_count=999)
        s = operator_signal(t)
        assert s.score <= 100

    def test_score_floor_zero(self):
        t = make_token(wallet_age_days=0.0, prior_success_count=0)
        s = operator_signal(t)
        assert s.score >= 0


class TestContractSignal:
    def test_returns_signal(self, elite_token):
        s = contract_signal(elite_token)
        assert s.name == "contract_signal"

    def test_weight(self, elite_token):
        s = contract_signal(elite_token)
        assert s.weight == 0.30

    def test_triggered_elite(self, elite_token):
        s = contract_signal(elite_token)
        assert s.triggered is True

    def test_not_triggered_raw(self, raw_token):
        s = contract_signal(raw_token)
        assert s.triggered is False

    def test_score_range(self, elite_token):
        s = contract_signal(elite_token)
        assert 0 <= s.score <= 100

    def test_triggered_requires_complexity(self):
        t = make_token(contract_complexity_score=40.0, lp_strategy_score=80.0)
        s = contract_signal(t)
        assert s.triggered is False

    def test_triggered_requires_lp(self):
        t = make_token(contract_complexity_score=80.0, lp_strategy_score=40.0)
        s = contract_signal(t)
        assert s.triggered is False

    def test_raw_keys(self, elite_token):
        s = contract_signal(elite_token)
        assert "contract_complexity" in s.raw
        assert "lp_strategy" in s.raw

    def test_score_averages_both(self):
        t = make_token(contract_complexity_score=80.0, lp_strategy_score=60.0)
        s = contract_signal(t)
        assert s.score == pytest.approx(70.0, abs=0.1)

    def test_score_capped_at_100(self):
        t = make_token(contract_complexity_score=100.0, lp_strategy_score=100.0)
        s = contract_signal(t)
        assert s.score <= 100

    def test_zero_scores(self):
        t = make_token(contract_complexity_score=0.0, lp_strategy_score=0.0)
        s = contract_signal(t)
        assert s.score == 0.0


class TestGrowthSignal:
    def test_returns_signal(self, elite_token):
        s = growth_signal(elite_token)
        assert s.name == "growth_signal"

    def test_weight(self, elite_token):
        s = growth_signal(elite_token)
        assert s.weight == 0.20

    def test_triggered_elite(self, elite_token):
        s = growth_signal(elite_token)
        assert s.triggered is True

    def test_not_triggered_raw(self, raw_token):
        s = growth_signal(raw_token)
        assert s.triggered is False

    def test_score_range(self, elite_token):
        s = growth_signal(elite_token)
        assert 0 <= s.score <= 100

    def test_triggered_requires_rate(self):
        t = make_token(community_build_rate=5.0, deploy_timing_score=80.0)
        s = growth_signal(t)
        assert s.triggered is False

    def test_triggered_requires_timing(self):
        t = make_token(community_build_rate=15.0, deploy_timing_score=40.0)
        s = growth_signal(t)
        assert s.triggered is False

    def test_raw_keys(self, elite_token):
        s = growth_signal(elite_token)
        assert "community_build_rate" in s.raw
        assert "deploy_timing" in s.raw

    def test_score_capped_at_100(self):
        t = make_token(community_build_rate=999.0, deploy_timing_score=100.0)
        s = growth_signal(t)
        assert s.score <= 100

    def test_zero_rate(self):
        t = make_token(community_build_rate=0.0, deploy_timing_score=0.0)
        s = growth_signal(t)
        assert s.score == 0.0


class TestPresenceSignal:
    def test_returns_signal(self, elite_token):
        s = presence_signal(elite_token)
        assert s.name == "presence_signal"

    def test_weight(self, elite_token):
        s = presence_signal(elite_token)
        assert s.weight == 0.15

    def test_triggered_elite(self, elite_token):
        s = presence_signal(elite_token)
        assert s.triggered is True

    def test_not_triggered_raw(self, raw_token):
        s = presence_signal(raw_token)
        assert s.triggered is False

    def test_score_range(self, elite_token):
        s = presence_signal(elite_token)
        assert 0 <= s.score <= 100

    def test_triggered_requires_fast_response(self):
        t = make_token(response_time_hours=12.0, cross_chain_presence=3)
        s = presence_signal(t)
        assert s.triggered is False

    def test_triggered_requires_cross_chain(self):
        t = make_token(response_time_hours=2.0, cross_chain_presence=1)
        s = presence_signal(t)
        assert s.triggered is False

    def test_slow_response_low_score(self):
        t = make_token(response_time_hours=25.0, cross_chain_presence=0)
        s = presence_signal(t)
        assert s.score < 10

    def test_raw_keys(self, elite_token):
        s = presence_signal(elite_token)
        assert "response_time_h" in s.raw
        assert "cross_chain" in s.raw

    def test_score_capped_at_100(self):
        t = make_token(response_time_hours=0.0, cross_chain_presence=99)
        s = presence_signal(t)
        assert s.score <= 100

    def test_score_floor_zero(self):
        t = make_token(response_time_hours=999.0, cross_chain_presence=0)
        s = presence_signal(t)
        assert s.score >= 0
