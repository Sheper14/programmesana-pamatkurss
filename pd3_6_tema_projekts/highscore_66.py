import os

# Mape, kurā atrodas šis fails (lai ceļi darbotos no jebkuras mapes)
MAPE = os.path.dirname(os.path.abspath(__file__))


def saglaba(vards, punkti, fails="66_highscore.csv"):
    """Pievieno rezultātu CSV faila beigās."""
    vards = vards.replace(",", " ")
    with open(os.path.join(MAPE, fails), "a", encoding="utf-8") as f:
        f.write(f"{vards},{punkti}\n")


def paradi_top(fails="66_highscore.csv"):
    """Nolasa CSV, sakārto pēc punktiem un izdrukā TOP 5."""
    rezultati = []
    try:
        with open(os.path.join(MAPE, fails), "r", encoding="utf-8") as f:
            for rinda in f:
                dalas = rinda.strip().split(",")
                # Izlaižam tukšas vai bojātas rindas
                if len(dalas) == 2 and dalas[1].isdigit():
                    rezultati.append({"vards": dalas[0], "punkti": int(dalas[1])})
    except FileNotFoundError:
        pass

    rezultati.sort(key=lambda x: x["punkti"], reverse=True)

    print("\n--- TOP 5 ---")
    if not rezultati:
        print("Rezultātu vēl nav.")
    for nr, r in enumerate(rezultati[:5], 1):
        print(f"{nr}. {r['vards']} - {r['punkti']}")