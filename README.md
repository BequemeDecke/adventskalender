# "Jingle Pace" Adventskalender🎄

![Thumbnail](thumbnail.png)

Ein kleines CLI-Skript, das 24 Markdown-Türchen (`1.md` bis `24.md`) mit zufällig verteilten Laufkilometern, Ruhetage-Überraschungen und lustigen Sprüchen erstellt.

## Features

- **Exakte Kilometerverteilung:** Verteilt deine gewünschte Gesamtdistanz zufällig auf die 24 Tage.
- **Verteilte Ruhetage:** Baut `0 km`-Tage ein und verhindert bei bis zu 12 Ruhetagen direkte Doppel-Ruhetage hintereinander.
- **Abwechslungsreiche Sprüche:** Mischt Lauf- und Ruhetag-Sprüche ohne unnötige Wiederholungen.
- **Aufräumen per Flag:** Löscht alle erzeugten `1.md`–`24.md`-Dateien sauber wieder weg.
- **Optionales `cowsay`:** Nutzt `cowsay`, falls installiert, und fällt sonst auf normale Terminal-Ausgabe zurück.

## Nutzung

Standardstart (**100 km** gesamt, **6 Ruhetage**):

```bash
python3 adventskalender.py
```

Eigene Gesamtkilometer und Ruhetage festlegen:

```bash
python3 adventskalender.py -k 80 -r 8
```

Alle 24 Türchen wieder löschen:

```bash
python3 adventskalender.py -d
```

## Optionen

| Flag | Langform | Standard | Beschreibung |
| :--- | :--- | :--- | :--- |
| `-k` | `--kilometer` | `100` | Gesamtkilometer über alle 24 Tage |
| `-r` | `--ruhetage` | `6` | Anzahl der Ruhetage (begrenzt auf `0` bis `23`) |
| `-d` | `--delete` | `false` | Löscht alle vorhandenen `1.md`–`24.md`-Dateien |
