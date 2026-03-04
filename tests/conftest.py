import pytest
from v99md.models import SkillPhase, SkillReport, SkillSignal, SkillToken


def make_token(**kwargs) -> SkillToken:
    defaults = dict(
        token_mint="V99mdXyz...pump",
        symbol="V99",
        wallet_age_days=365.0,
        prior_success_count=2,
        contract_complexity_score=75.0,
        deploy_timing_score=70.0,
        lp_strategy_score=72.0,
        community_build_rate=15.0,
        response_time_hours=3.0,
        cross_chain_presence=2,
    )
    defaults.update(kwargs)
    return SkillToken(**defaults)


def make_signal(name="operator_signal", weight=0.35, triggered=True, score=80.0, raw=None) -> SkillSignal:
    return SkillSignal(
        name=name,
        weight=weight,
        triggered=triggered,
        score=score,
        raw=raw or {},
    )


def make_report(**kwargs) -> SkillReport:
    signals = kwargs.pop(
        "signals",
        [make_signal(weight=0.35, score=85.0), make_signal(name="s2", weight=0.65, score=70.0)],
    )
    defaults = dict(
        token_mint="V99mdXyz...pump",
        symbol="V99",
        phase=SkillPhase.ELITE,
        skill_score=85.0,
        signals=signals,
        v99_read="v99.md: elite. AI confirms high-skill operator. clean execution fingerprint.",
    )
    defaults.update(kwargs)
    return SkillReport(**defaults)


@pytest.fixture
def elite_token():
    return make_token(
        wallet_age_days=730.0,
        prior_success_count=4,
        contract_complexity_score=92.0,
        deploy_timing_score=90.0,
        lp_strategy_score=88.0,
        community_build_rate=30.0,
        response_time_hours=1.0,
        cross_chain_presence=3,
    )


@pytest.fixture
def skilled_token():
    return make_token(
        wallet_age_days=300.0,
        prior_success_count=1,
        contract_complexity_score=70.0,
        deploy_timing_score=65.0,
        lp_strategy_score=68.0,
        community_build_rate=12.0,
        response_time_hours=5.0,
        cross_chain_presence=2,
    )


@pytest.fixture
def basic_token():
    return make_token(
        wallet_age_days=90.0,
        prior_success_count=0,
        contract_complexity_score=40.0,
        deploy_timing_score=35.0,
        lp_strategy_score=38.0,
        community_build_rate=4.0,
        response_time_hours=18.0,
        cross_chain_presence=1,
    )


@pytest.fixture
def raw_token():
    return make_token(
        wallet_age_days=5.0,
        prior_success_count=0,
        contract_complexity_score=8.0,
        deploy_timing_score=5.0,
        lp_strategy_score=6.0,
        community_build_rate=0.5,
        response_time_hours=48.0,
        cross_chain_presence=0,
    )


@pytest.fixture
def token_collection(elite_token, skilled_token, basic_token, raw_token):
    return [elite_token, skilled_token, basic_token, raw_token]
