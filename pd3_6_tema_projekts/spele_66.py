import random


def nolasa_atbildi(skaits):
    """Prasa atbildi, līdz ievadīts skaitlis no 1 līdz skaits."""
    while True:
        teksts = input("Atbilde: ")
        if teksts.isdigit() and 1 <= int(teksts) <= skaits:
            return int(teksts) - 1
        print(f"Ievadi skaitli no 1 līdz {skaits}.")


def spele_quiz(jautajumi, vards):
    """Uzdod 5 nejaušus jautājumus un atgriež iegūtos punktus."""
    punkti = 0
    izveleti = random.sample(jautajumi, min(5, len(jautajumi)))

    for nr, j in enumerate(izveleti, 1):
        print(f"\n{nr}. {j['teksts']}")
        for i, variants in enumerate(j["varianti"], 1):
            print(f"  {i}) {variants}")

        atbilde = nolasa_atbildi(len(j["varianti"]))
        if atbilde == j["pareizais"]:
            print("Pareizi!")
            punkti += 1
        else:
            print(f"Nepareizi. Pareizā atbilde: {j['varianti'][j['pareizais']]}")

    print(f"\n{vards}, tavi punkti: {punkti} no {len(izveleti)}")
    return punkti
