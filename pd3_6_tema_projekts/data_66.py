import json


def ielade_jautajumus(fails="66_jautajumi.json"):
    """Nolasa jautājumus no JSON faila un atgriež sarakstu."""
    try:
        with open(fails, "r", encoding="utf-8") as f:
            jautajumi = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        print("Neizdevās nolasīt jautājumu failu.")
        return []

    # Paturam tikai pareizi uzbūvētus jautājumus
    derigi = []
    for j in jautajumi:
        if "teksts" in j and "varianti" in j and "pareizais" in j:
            derigi.append(j)
    return derigi
