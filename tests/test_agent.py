import pytest
from tests.conftest import make_token
from v99md.models import SkillPhase, SkillReport
from v99md.agent import V99Agent, assess, assess_batch, top_skill


class TestAssess:
    def test_returns_report(self, elite_token):
        r = assess(elite_token)
        assert isinstance(r, SkillReport)

    def test_symbol_preserved(self, elite_token):
        r = assess(elite_token)
        assert r.symbol == elite_token.symbol

    def test_token_mint_preserved(self, elite_token):
        r = assess(elite_token)
        assert r.token_mint == elite_token.token_mint

    def test_elite_token_phase(self, elite_token):
        r = assess(elite_token)
        assert r.phase in (SkillPhase.ELITE, SkillPhase.SKILLED)

    def test_raw_token_phase(self, raw_token):
        r = assess(raw_token)
        assert r.phase in (SkillPhase.RAW, SkillPhase.BASIC)

    def test_four_signals_returned(self, elite_token):
        r = assess(elite_token)
        assert len(r.signals) == 4

    def test_signal_names(self, elite_token):
        r = assess(elite_token)
        names = {s.name for s in r.signals}
        assert "operator_signal" in names
        assert "contract_signal" in names
        assert "growth_signal" in names
        assert "presence_signal" in names

    def test_skill_score_range(self, elite_token):
        r = assess(elite_token)
        assert 0 <= r.skill_score <= 100

    def test_v99_read_populated(self, elite_token):
        r = assess(elite_token)
        assert r.v99_read and len(r.v99_read) > 0

    def test_is_skilled_true_for_elite(self, elite_token):
        r = assess(elite_token)
        assert r.is_skilled is True

    def test_is_skilled_false_for_raw(self, raw_token):
        r = assess(raw_token)
        assert r.is_skilled is False

    def test_triggered_count_range(self, elite_token):
        r = assess(elite_token)
        assert 0 <= r.triggered_count <= 4

    def test_high_score_elite(self, elite_token):
        r = assess(elite_token)
        assert r.skill_score > 50

    def test_low_score_raw(self, raw_token):
        r = assess(raw_token)
        assert r.skill_score < 50

    def test_score_matches_phase(self, elite_token):
        r = assess(elite_token)
        if r.phase == SkillPhase.ELITE:
            assert r.skill_score >= 76
        elif r.phase == SkillPhase.SKILLED:
            assert 51 <= r.skill_score < 76


class TestAssessBatch:
    def test_returns_list(self, token_collection):
        results = assess_batch(token_collection)
        assert isinstance(results, list)

    def test_length_matches(self, token_collection):
        results = assess_batch(token_collection)
        assert len(results) == len(token_collection)

    def test_all_reports(self, token_collection):
        results = assess_batch(token_collection)
        assert all(isinstance(r, SkillReport) for r in results)

    def test_empty_list(self):
        assert assess_batch([]) == []

    def test_single_token(self, elite_token):
        results = assess_batch([elite_token])
        assert len(results) == 1

    def test_order_preserved(self, token_collection):
        results = assess_batch(token_collection)
        for t, r in zip(token_collection, results):
            assert r.symbol == t.symbol

    def test_independent_scores(self):
        t1 = make_token(wallet_age_days=730.0, prior_success_count=5, contract_complexity_score=95.0, lp_strategy_score=95.0)
        t2 = make_token(wallet_age_days=1.0, prior_success_count=0, contract_complexity_score=5.0, lp_strategy_score=5.0)
        results = assess_batch([t1, t2])
        assert results[0].skill_score > results[1].skill_score


class TestTopSkill:
    def test_returns_report(self, token_collection):
        r = top_skill(token_collection)
        assert isinstance(r, SkillReport)

    def test_returns_highest_score(self, token_collection):
        r = top_skill(token_collection)
        all_reports = assess_batch(token_collection)
        max_score = max(rep.skill_score for rep in all_reports)
        assert r.skill_score == max_score

    def test_empty_returns_none(self):
        assert top_skill([]) is None

    def test_single_token(self, elite_token):
        r = top_skill([elite_token])
        assert r.symbol == elite_token.symbol

    def test_elite_wins_over_raw(self, elite_token, raw_token):
        r = top_skill([elite_token, raw_token])
        assert r.symbol == elite_token.symbol


class TestV99Agent:
    def test_assess_method(self, elite_token):
        agent = V99Agent()
        r = agent.assess(elite_token)
        assert isinstance(r, SkillReport)

    def test_assess_batch_method(self, token_collection):
        agent = V99Agent()
        results = agent.assess_batch(token_collection)
        assert len(results) == len(token_collection)

    def test_top_skill_method(self, token_collection):
        agent = V99Agent()
        r = agent.top_skill(token_collection)
        assert isinstance(r, SkillReport)

    def test_top_skill_empty(self):
        agent = V99Agent()
        assert agent.top_skill([]) is None

    def test_agent_instance(self):
        agent = V99Agent()
        assert isinstance(agent, V99Agent)
