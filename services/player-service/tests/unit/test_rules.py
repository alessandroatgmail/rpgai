"""
Unit tests for player domain rules.
No database, no broker, no I/O of any kind — just pure Python functions.
These run instantly and should always be green.
"""

import pytest
from app.domain.rules import (
    MAX_LEVEL,
    apply_damage,
    apply_healing,
    compute_level,
    is_dead,
    xp_for_next_level,
)


class TestApplyDamage:
    def test_reduces_hp_by_damage_amount(self) -> None:
        assert apply_damage(current_hp=100, damage=30) == 70

    def test_hp_cannot_go_below_zero(self) -> None:
        assert apply_damage(current_hp=10, damage=999) == 0

    def test_zero_damage_leaves_hp_unchanged(self) -> None:
        assert apply_damage(current_hp=50, damage=0) == 50


class TestApplyHealing:
    def test_increases_hp_by_heal_amount(self) -> None:
        assert apply_healing(current_hp=50, max_hp=100, amount=30) == 80

    def test_hp_cannot_exceed_max(self) -> None:
        assert apply_healing(current_hp=90, max_hp=100, amount=50) == 100

    def test_healing_at_full_hp_is_noop(self) -> None:
        assert apply_healing(current_hp=100, max_hp=100, amount=10) == 100


class TestIsDead:
    def test_dead_when_hp_is_zero(self) -> None:
        assert is_dead(0) is True

    def test_alive_when_hp_is_positive(self) -> None:
        assert is_dead(1) is False


class TestComputeLevel:
    def test_starts_at_level_one(self) -> None:
        assert compute_level(0) == 1

    def test_reaches_level_two_at_threshold(self) -> None:
        assert compute_level(100) == 2

    def test_does_not_exceed_max_level(self) -> None:
        assert compute_level(999_999) == MAX_LEVEL


class TestXpForNextLevel:
    def test_returns_threshold_for_next_level(self) -> None:
        assert xp_for_next_level(1) == 100

    def test_returns_none_at_max_level(self) -> None:
        assert xp_for_next_level(MAX_LEVEL) is None