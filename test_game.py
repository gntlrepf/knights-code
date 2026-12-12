import random

import game

answers = []


def fake_input(prompt=""):
    if answers:
        return answers.pop(0)
    return ""


def fake_print(*args):
    pass


game.input = fake_input
game.print = fake_print

LEVELS = [
    game.level_goblin,
    game.level_troll,
    game.level_skeleton,
    game.level_mage,
    game.level_vampire,
    game.level_dragon,
]


def fight_is_over(command, *args):
    try:
        command(*args)
    except game.FightOver:
        return True
    return False


def enemy_of(level):
    level()
    return str(game.fight["hp"]) + str(game.fight["plan"]) + str(game.fight["cycle"])


def test_attack_takes_two_hp():
    game.start_fight("гоблин", 6, ["rest", "rest"], [])
    game.attack()
    assert game.enemy_hp() == 4


def test_attack_without_shield_loses():
    game.start_fight("гоблин", 6, ["hit"], [])
    assert fight_is_over(game.attack)
    assert game.fight["won"] == False


def test_block_stops_hit():
    game.start_fight("гоблин", 6, ["hit", "rest"], [])
    assert not fight_is_over(game.block)
    assert game.enemy_hp() == 6


def test_magic_needs_same_shield():
    game.start_fight("маг", 4, [5, "rest"], [])
    assert not fight_is_over(game.block, 5)
    game.start_fight("маг", 4, [5, "rest"], [])
    assert fight_is_over(game.block, 3)


def test_last_hit_wins():
    game.start_fight("гоблин", 2, ["rest"], [])
    assert fight_is_over(game.attack)
    assert game.fight["won"] == True


def test_right_code_wins():
    game.start_fight("гоблин", 4, ["hit", "rest", "rest"], [])
    answers.extend(["block(); attack(); attack()", ""])
    assert game.play([], 5, {}, "") == True


def test_wrong_code_loses():
    game.start_fight("гоблин", 4, ["hit", "rest", "rest"], [])
    answers.extend(["attack()", ""])
    assert game.play([], 5, {}, "") == False


def test_level_needs_its_word():
    game.start_fight("тролль", 4, [], ["rest"])
    answers.extend(["attack(); attack()", ""])
    assert game.play(["for"], 5, {}, "") == False


def test_goblin_plan_is_two_hits_three_rests():
    for i in range(50):
        game.level_goblin()
        assert sorted(game.fight["plan"]) == ["hit", "hit", "rest", "rest", "rest"]


def test_random_enemies_are_different():
    for level in LEVELS:
        enemies = set()
        for i in range(50):
            enemies.add(enemy_of(level))
        assert len(enemies) > 5, level.__name__


def test_same_seed_gives_same_enemy():
    for level in LEVELS:
        random.seed(42)
        first = enemy_of(level)
        random.seed(42)
        second = enemy_of(level)
        assert first == second, level.__name__


TESTS = [
    test_attack_takes_two_hp,
    test_attack_without_shield_loses,
    test_block_stops_hit,
    test_magic_needs_same_shield,
    test_last_hit_wins,
    test_right_code_wins,
    test_wrong_code_loses,
    test_level_needs_its_word,
    test_goblin_plan_is_two_hits_three_rests,
    test_random_enemies_are_different,
    test_same_seed_gives_same_enemy,
]

if __name__ == "__main__":
    for test in TESTS:
        test()
        print("OK ", test.__name__)
    print("Все тесты прошли:", len(TESTS))
