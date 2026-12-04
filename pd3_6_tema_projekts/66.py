from data_66 import ielade_jautajumus
from spele_66 import spele_quiz
from highscore_66 import saglaba, paradi_top


def main():
    jautajumi = ielade_jautajumus()
    if not jautajumi:
        print("Spēli nevar sākt bez jautājumiem.")
        return

    vards = input("Ievadi savu vārdu: ").strip()
    if vards == "":
        vards = "Anonīms"

    punkti = spele_quiz(jautajumi, vards)
    saglaba(vards, punkti)
    paradi_top()


main()
