import random

MAX_TURNS = 300
WORDS = {"hit": "удар", "rest": "отдых"}


class FightOver(Exception):
    pass


fight = {}


def start_fight(name, hp, plan, cycle, hidden=False):
    fight.clear()
    fight.update(name=name, hp=hp, plan=plan, cycle=cycle, hidden=hidden, turn=0, won=False)


def next_move():
    turn = fight["turn"]
    fight["turn"] += 1
    if fight["turn"] > MAX_TURNS:
        print("Бой идёт слишком долго — рыцарь устал. Поражение.")
        raise FightOver
    plan = fight["plan"]
    cycle = fight["cycle"]
    if turn < len(plan):
        return plan[turn]
    if not cycle:
        print("Время вышло: " + fight["name"] + " ещё жив и убежал за подмогой. Поражение.")
        raise FightOver
    return cycle[(turn - len(plan)) % len(cycle)]


def attack():
    move = next_move()
    n = fight["turn"]
    name = fight["name"]
    if move != "rest":
        print(f"Ход {n}: {name} бьёт, а ты без щита — поражение!")
        raise FightOver
    fight["hp"] -= 2
    if fight["hidden"]:
        print(f"Ход {n}: ты бьёшь — попал!")
    else:
        print(f"Ход {n}: ты бьёшь — у врага {max(fight['hp'], 0)} HP")
    if fight["hp"] <= 0:
        fight["won"] = True
        print("ПОБЕДА!")
        raise FightOver


def block(power=0):
    move = next_move()
    n = fight["turn"]
    name = fight["name"]
    if move == "rest":
        print(f"Ход {n}: {name} отдыхает — блок потрачен зря")
    elif move == "hit":
        print(f"Ход {n}: {name} бьёт — блок!")
    elif power == move:
        print(f"Ход {n}: магия силы {move} — щит силы {power} выдержал!")
    else:
        print(f"Ход {n}: магия силы {move}, а щит силы {power} — поражение!")
        raise FightOver


def enemy_hp():
    return fight["hp"]


def read_code():
    print("Твой код (пустая строка — запуск, exit — выход):")
    lines = []
    while True:
        line = input(">>> " if not lines else "... ")
        if line.strip() == "":
            break
        lines.append(line)
    return "\n".join(lines)


def play(required, max_commands, extra, hint):
    code = read_code()
    if code.strip() in ("exit", "выход"):
        print("Пока!")
        raise SystemExit
    if code == "":
        print("Ты ничего не написал — враг заскучал и ушёл.")
        return False
    for word in required:
        if word not in code:
            print(f"На этом уровне в коде обязательно должно быть: {word}")
            return False
    commands = code.count("attack(") + code.count("block(")
    if commands > max_commands:
        print(f"Слишком много команд: {commands}. Уложись в {max_commands} — остальное пусть делает цикл.")
        return False

    env = {"attack": attack, "block": block, "enemy_hp": enemy_hp}
    env.update(extra)
    print()
    try:
        exec(code, env)
        print("Код закончился, а враг ещё жив. Поражение.")
    except FightOver:
        pass
    except SyntaxError:
        print("Python не понял код. Проверь скобки, двоеточия и точки с запятой.")
    except NameError as error:
        print("Неизвестное имя в коде:", error)
    except KeyboardInterrupt:
        print("Код остановлен.")
    except Exception as error:
        print("Ошибка в коде:", error)

    if not fight["won"]:
        print("Подсказка:", hint)
    return fight["won"]


def level_goblin():
    plan = ["hit", "hit", "rest", "rest", "rest"]
    random.shuffle(plan)
    start_fight("гоблин", 6, plan, [])

    print("=== Уровень 1: Гоблин ===")
    print("Твой рыцарь слушается команд на Python:")
    print("  attack()  — удар мечом, 2 урона (только когда враг отдыхает!)")
    print("  block()   — щит, удар врага не пройдёт")
    print("Одна команда — один ход. Команды пиши через точку с запятой:")
    print("  block(); attack()")
    print()
    print("Гоблин: 6 HP. Пропустишь хоть один удар — проиграл.")
    steps = [f"ход {i + 1} — {WORDS[m]}" for i, m in enumerate(plan)]
    print("План гоблина: " + ", ".join(steps) + ".")
    print()
    return play([], 5, {}, "когда гоблин бьёт — block(), когда отдыхает — attack().")


def level_troll():
    pattern = ["hit", "rest"]
    if random.random() < 0.5:
        pattern.append(random.choice(["hit", "rest"]))
    random.shuffle(pattern)
    repeats = random.randint(4, 7)
    hp = 2 * pattern.count("rest") * repeats
    start_fight("тролль", hp, [], pattern)

    print("=== Уровень 2: Тролль ===")
    print("Новое: цикл for. Он повторяет команды несколько раз:")
    print("  for i in range(3): attack()")
    print("Это то же самое, что attack(); attack(); attack()")
    print()
    print(f"Тролль: {hp} HP.")
    print("План тролля по кругу: " + ", ".join(WORDS[m] for m in pattern) + " — и снова сначала.")
    print(f"Задание: победи тролля циклом for i in range(...). Команд в коде — не больше {len(pattern)}.")
    print()
    return play(["for", "range"], len(pattern), {},
                "один круг цикла — один круг плана тролля. Посчитай, сколько кругов нужно, чтобы снять все HP.")


def level_skeleton():
    pattern = ["hit", "rest"]
    random.shuffle(pattern)
    hp = 2 * random.randint(3, 9)
    start_fight("скелет", hp, [], pattern, hidden=True)

    print("=== Уровень 3: Скелет ===")
    print("Новое: цикл while. Он повторяет команды, ПОКА условие верно:")
    print("  while enemy_hp() > 0: attack()")
    print("enemy_hp() — сколько HP осталось у врага.")
    print()
    print("Скелет: ??? HP — неизвестно, сколько раз бить, поэтому for не подойдёт.")
    print("План скелета по кругу: " + ", ".join(WORDS[m] for m in pattern) + " — и снова сначала.")
    print("Задание: победи скелета циклом while. Команд в коде — не больше 2.")
    print()
    return play(["while"], 2, {},
                "while enemy_hp() > 0: ... — а внутри block() и attack() в том же порядке, что удар и отдых в плане.")


def level_mage():
    spells = random.sample(range(1, 10), random.randint(4, 6))
    plan = []
    for power in sorted(spells):
        plan.append(power)
        plan.append("rest")
    start_fight("маг", 2 * len(spells), plan, [])

    print("=== Уровень 4: Маг ===")
    print("Новое: sorted(список) — выдаёт список по порядку, от меньшего к большему:")
    print("  sorted([5, 1, 3])  ->  [1, 3, 5]")
    print("И ещё: block(n) — щит силы n. Магию отбивает только щит точно такой же силы.")
    print()
    print(f"Маг: {2 * len(spells)} HP. Его заклинания записаны в списке:")
    print(f"  spells = {spells}")
    print("Маг бросает их от самого слабого к самому сильному, после каждого — отдыхает один ход.")
    print("Задание: победи мага с помощью sorted. Команд в коде — не больше 2.")
    print()
    return play(["sorted"], 2, {"spells": spells},
                "for s in sorted(spells): ... — внутри цикла s будет силой очередного заклинания.")


def level_vampire():
    bats = ["мышь"] * random.randint(11, 19)
    pattern = ["hit", "rest"]
    random.shuffle(pattern)
    start_fight("вампир", 2 * len(bats), pattern * len(bats), [])

    print("=== Уровень 5: Вампир ===")
    print("Новое: len(список) — считает, сколько в списке элементов:")
    print("  len([5, 1, 3])  ->  3")
    print()
    print("Вампир насылает летучих мышей. Вот они:")
    print(f"  bats = {bats}")
    print(f"Вампир: по 2 HP за каждую мышь. На каждую мышь у него один круг: "
          + ", ".join(WORDS[m] for m in pattern) + ".")
    print("Считать мышей глазами долго — пусть считает Python.")
    print("Задание: победи вампира с помощью len. Команд в коде — не больше 2.")
    print()
    return play(["len"], 2, {"bats": bats},
                "for i in range(len(bats)): ... — цикл повторится столько раз, сколько мышей.")


def level_dragon():
    fires = random.sample(range(1, 30), random.randint(7, 11))
    pattern = ["hit", "rest"]
    random.shuffle(pattern)
    hp = 2 * len(fires) + 2 * random.randint(3, 6)
    plan = sorted(fires) + ["rest"] * len(fires)
    start_fight("дракон", hp, plan, pattern, hidden=True)

    print("=== Уровень 6: Дракон ===")
    print("Финальный босс! Нужны все команды сразу. Пиши код в несколько строк:")
    print("каждый цикл — на своей строке.")
    print()
    print("Дракон: ??? HP. Бой идёт в три этапа:")
    print("  1) Огонь. Силы огненных шаров записаны в списке:")
    print(f"       fires = {fires}")
    print("     Дракон выпускает их от слабого к сильному, без отдыха. Нужен block(n) точной силы.")
    print("  2) Сон. Дракон спит ровно столько ходов, сколько было шаров, — бей!")
    print("  3) Ярость. Дальше по кругу: " + ", ".join(WORDS[m] for m in pattern)
          + " — пока у дракона не кончатся HP.")
    print("Задание: используй for, range, len, sorted и while. Команд в коде — не больше 4.")
    print()
    return play(["for", "range", "len", "sorted", "while"], 4, {"fires": fires},
                "три строки: for с sorted(fires) — для огня, for с range(len(fires)) — для сна, while enemy_hp() > 0 — для ярости.")


levels = [level_goblin, level_troll, level_skeleton, level_mage, level_vampire, level_dragon]

def main():
    for level in levels:
        while not level():
            print()
            print("Попробуй ещё раз — у врага будет новый план!")
            print()
        print()
    print("Ты прошёл всю игру! Теперь ты настоящий рыцарь кода.")


if __name__ == "__main__":
    main()
