"""
Pure business logic for the player domain.
No FastAPI, no SQLModel, no RabbitMQ — only plain Python.
This makes every function here unit-testable without any I/O.
"""

# Experience points required to reach each level.
# Index = level, value = XP threshold.
# Level 1 starts at 0 XP; level 2 requires 100 XP, and so on.
XP_THRESHOLDS: list[int] = [0, 100, 250, 500, 900, 1500]
MAX_LEVEL = len(XP_THRESHOLDS)


def apply_damage(current_hp: int, damage: int) -> int:
    """Returns new HP after taking damage. HP cannot go below 0."""
    return max(0, current_hp - damage)


def apply_healing(current_hp: int, max_hp: int, amount: int) -> int:
    """Returns new HP after healing. HP cannot exceed max_hp."""
    return min(max_hp, current_hp + amount)


def is_dead(current_hp: int) -> bool:
    return current_hp <= 0


def compute_level(experience: int) -> int:
    """
    Returns the level corresponding to the given experience total.
    Stops at MAX_LEVEL even if XP exceeds the last threshold.
    """
    level = 1
    for threshold in XP_THRESHOLDS[1:]:
        if experience >= threshold:
            level += 1
        else:
            break
    return min(level, MAX_LEVEL)


def xp_for_next_level(current_level: int) -> int | None:
    """
    Returns the XP required to reach the next level,
    or None if the player is already at max level.
    """
    if current_level >= MAX_LEVEL:
        return None
    return XP_THRESHOLDS[current_level]