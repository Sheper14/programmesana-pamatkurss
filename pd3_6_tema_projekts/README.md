# Quiz spēle ar Highscore

Programmēšanas pamatkursa 6. tēmas noslēguma projekts. Spēlētājs ievada vārdu, atbild uz 5 nejaušiem jautājumiem par Latviju, un rezultāts tiek saglabāts CSV failā. Beigās tiek parādīts TOP 5.

Autors: **Markuss Rozentāls**

## Kā palaist

1. Atvērt mapi VS Code.
2. Atvērt failu `66.py` un to palaist.
3. Ievadīt vārdu un atbildēt uz jautājumiem, ievadot atbildes numuru (1, 2 vai 3).

Jāpalaiž tieši `66.py`, jo tas pats importē pārējos moduļus.

## Failu struktura

| Fails | Ko dara |
| ----- | ------- |
| `66.py` | Galvenais fails, savieno visus moduļus |
| `data_66.py` | Jautājumu ielāde no JSON |
| `spele_66.py` | Spēles cikls un punktu skaitīšana |
| `highscore_66.py` | Rezultātu saglabāšana un TOP 5 |
| `66_jautajumi.json` | Jautājumi (10 gab.) |
| `66_highscore.csv` | Rezultāti, izveidojas pēc pirmās spēles |

## JSON formāts

Fails `66_jautajumi.json` ir saraksts ar vārdnīcām. Katrs jautājums izskatās šādi:

```json
{
    "teksts": "Kāda ir Latvijas galvaspilsēta?",
    "varianti": ["Rīga", "Liepāja", "Daugavpils"],
    "pareizais": 0
}
```

- `teksts` ir jautājuma teksts.
- `varianti` ir atbilžu varianti.
- `pareizais` ir pareizā varianta indekss, skaitot no 0 (`0` ir pirmais variants).

Jaunu jautājumu var pievienot, nokopējot šādu bloku un atdalot ar komatu. Spēlei vajag vismaz 5 jautājumus, lai uzdotu 5.

## CSV formāts

Katra rinda failā `66_highscore.csv` ir `vards,punkti`, piemēram:

```
Anna,4
Jānis,5
```

Jauni rezultāti tiek pievienoti faila beigās, vecie netiek dzēsti.

## Licence

MIT
