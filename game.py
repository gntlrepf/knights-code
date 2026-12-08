print("=== Уровень 1: Гоблин ===")
print("Твой рыцарь слушается команд на Python:")
print("  attack()  — удар мечом, 2 урона")
print("  block()   — щит, удар босса не пройдёт")
print("Пиши команды в одну строку через точку с запятой, например:")
print("  block(); attack()")
print()
print("Гоблин: 6 HP, бьёт на 3. У тебя 3 HP — пропустишь удар, и ты проиграл.")
print("План гоблина: ход 1 — удар, ход 2 — отдых, ход 3 — отдых, ход 4 — удар, ход 5 — отдых.")
print()

code = input("Твой код: ")
code = code.replace(" ", "")

level1_won = False
if code == "block();attack();attack();block();attack()":
    print("Ход 1: гоблин бьёт — блок!")
    print("Ход 2: ты бьёшь — у гоблина 4 HP")
    print("Ход 3: ты бьёшь — у гоблина 2 HP")
    print("Ход 4: гоблин бьёт — блок!")
    print("Ход 5: ты бьёшь — у гоблина 0 HP")
    print("ПОБЕДА!")
    level1_won = True
elif code == "":
    print("Ты ничего не написал — гоблин заскучал и ушёл.")
elif "()" not in code:
    print("Забыл скобки: команды пишутся так — attack(), block().")
elif "block()" not in code:
    print("Ты ни разу не поставил блок — гоблин ударил, и ты проиграл.")
else:
    print("Не получилось. Смотри на план: когда гоблин бьёт — block(), когда отдыхает — attack().")

if level1_won:
    print()
    print("=== Уровень 2: Тролль ===")
    print("Новое: цикл for. Он повторяет команды несколько раз:")
    print("  for i in range(3): attack()")
    print("Это то же самое, что attack(); attack(); attack()")
    print()
    print("Тролль: 10 HP, бьёт на 5. У тебя 5 HP.")
    print("План тролля: удар, отдых, удар, отдых... и так по кругу.")
    print("Задание: победи тролля одной строкой с циклом for.")
    print()

    code = input("Твой код: ")
    code = code.replace(" ", "")

    if code == "foriinrange(5):block();attack()":
        print("Цикл 5 раз повторил block(); attack():")
        print("тролль бьёт — блок, ты бьёшь — минус 2 HP. 10 - 2 * 5 = 0")
        print("ПОБЕДА! Ты прошёл всю игру!")
    elif code == "block();attack();block();attack();block();attack();block();attack();block();attack()":
        print("Тролль побеждён, но без цикла. Сократи код с помощью for!")
    elif code == "foriinrange(5):attack();block()":
        print("Тролль бьёт первым, а ты атаковал без блока — поражение. Поменяй команды местами.")
    elif "for" not in code:
        print("Здесь нужен цикл for.")
    elif "block()" not in code:
        print("Без блока тролль сразу тебя победит.")
    else:
        print("Не получилось. Связка block(); attack() снимает 2 HP. Сколько раз её повторить, чтобы снять 10?")
else:
    print()
    print("Игра окончена. Запусти её ещё раз и попробуй снова!")
