import argparse
import random
import shutil
import subprocess
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
FIGURES_DIR = BASE_DIR / "figures"
TUERCHEN_DIR = BASE_DIR / "tuerchen"
STRAVA_CLAUS_COW = FIGURES_DIR / "strava-claus.cow"

sprueche_laufen = [
    "Haha, du musst heute {km} km joggen gehen. Viel Spaß! :)\n",
    "Der Weihnachtsmann hat entschieden: {km} km stehen heute auf dem Plan!\n",
    "Keine Ausreden! Heute läufst du {km} km. Deine Couch wird dich vermissen.\n",
    "Überraschung! Heute gibt's {km} km statt Schokolade!\n",
    "Deine Laufschuhe haben heute Langeweile. Ab geht's für {km} km!\n",
    "Heute darfst du {km} km laufen. Betrachte es als Geschenk an deine Beine.\n",
    "Ho ho ho! Heute heißt es: {km} km laufen statt Plätzchen essen!\n",
    "Dein innerer Schweinehund hat heute Urlaub. Du läufst {km} km!\n",
    "Breaking News: Eine Person muss heute {km} km laufen. Diese Person bist du.\n",
    "Weihnachten kommt näher, deine Kilometer auch. Heute: {km} km!\n",
    "Deine Garmin hat schon Angst: Heute werden es {km} km!\n",
    "Ein kleiner Lauf für die Menschheit, ein großer Lauf für deine Beine: {km} km!\n",
    "Der Weihnachtsbraten läuft sich nicht von allein ab. Heute: {km} km!\n",
    "Wer Plätzchen essen will, muss auch laufen. Heute stehen {km} km an.\n",
    "Du wolltest doch fitter werden? Tja, heute sind es {km} km!\n",
    "Lauf Forrest, lauf! Und zwar genau {km} km!\n",
    "Deine Beine haben sich beschwert. Ich habe sie ignoriert. Heute: {km} km!\n",
    "Heute ist dein Glückstag! Du darfst {km} km laufen!\n",
    "Überraschung hinter Türchen {tag}: {km} km! Gern geschehen.\n",
    "Der Weihnachtswichtel war fleißig und hat dir {km} km dagelassen.\n",
    "Heute wird nicht gechillt, heute werden {km} km gesammelt!\n",
    "Deine Laufschuhe rufen nach dir. Sie wollen heute {km} km sehen!\n",
    "Das Christkind schenkt dir heute {km} km. Wie großzügig!\n",
]

sprueche_ruhetag = [
    "0 km! Heute hat selbst der Weihnachtsmann Mitleid. Füße hoch und Plätzchen essen!\n",
    "Jackpot hinter Türchen {tag}: Heute ist Ruhetag (0 km)!\n",
    "Dein innerer Schweinehund hat gewonnen: 0 km heute. Genieß die Couch!\n",
    "0 km! Deine Laufschuhe haben heute offiziell frei.\n",
    "Weihnachtswunder! Heute stehen exakt 0 km auf dem Plan.\n",
    "Regeneration muss auch sein: 0 km heute. Morgen geht's dafür wieder rund!\n",
]


def tuerchen_figuren():
    if not FIGURES_DIR.is_dir():
        return []
    return [
        datei
        for datei in sorted(FIGURES_DIR.glob("*.cow"))
        if datei.name != "strava-claus.cow"
    ]


def render_cow(message, cow_file=None):
    message_clean = message.strip()
    if shutil.which("cowsay"):
        cmd = ["cowsay", "-W", "120"]
        if cow_file and cow_file.exists():
            cmd.extend(["-f", str(cow_file)])
        cmd.append(message_clean)
        result = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if result.returncode == 0 and result.stdout:
            return result.stdout.rstrip()
    return message_clean


def strava_claus(message):
    ausgabe = render_cow(message, cow_file=STRAVA_CLAUS_COW)
    print(ausgabe)
    if not shutil.which("cowsay"):
        print("(Installiere cowsay für die volle Erfahrung!)")


def ruhetag_positionen(ruhetage):
    if ruhetage <= 0:
        return set()
    if ruhetage <= 12:
        lauftage = 24 - ruhetage
        slots = list(range(lauftage + 1))
        chosen = sorted(random.sample(slots, k=ruhetage))
        return {pos + i for i, pos in enumerate(chosen)}
    positions = []
    for i in range(ruhetage):
        pos = round(i * 24 / ruhetage)
        positions.append(min(23, pos))
    return set(positions)


def kilometer_verteilen(gesamt_km, ruhetage):
    gesamt_km = max(0, gesamt_km)
    lauftage = 24 - ruhetage
    max_tages_km = 15
    if gesamt_km > lauftage * max_tages_km:
        max_tages_km = (gesamt_km + lauftage - 1) // lauftage
    strecken = [0] * lauftage
    rest_km = gesamt_km
    while rest_km > 0:
        idx = random.randrange(lauftage)
        if strecken[idx] < max_tages_km:
            strecken[idx] += 1
            rest_km -= 1
    random.shuffle(strecken)
    ruhe_idx = ruhetag_positionen(ruhetage)
    eintraege = []
    lauf_iter = iter(strecken)
    for tag_idx in range(24):
        if tag_idx in ruhe_idx:
            eintraege.append(("ruhe", 0))
        else:
            eintraege.append(("lauf", next(lauf_iter)))
    return eintraege


def tuerchen_generieren(gesamt_km, ruhetage):
    TUERCHEN_DIR.mkdir(parents=True, exist_ok=True)
    plan = kilometer_verteilen(gesamt_km, ruhetage)
    verfuegbare_laufsprueche = random.sample(sprueche_laufen, k=min(24, len(sprueche_laufen)))
    verfuegbare_ruhesprueche = random.sample(sprueche_ruhetag, k=min(ruhetage, len(sprueche_ruhetag)))
    figuren = tuerchen_figuren()

    for tag, (typ, km) in enumerate(plan, start=1):
        if typ == "ruhe":
            spruch = verfuegbare_ruhesprueche.pop() if verfuegbare_ruhesprueche else random.choice(sprueche_ruhetag)
        else:
            spruch = verfuegbare_laufsprueche.pop() if verfuegbare_laufsprueche else random.choice(sprueche_laufen)

        text = spruch.format(km=km, tag=tag)
        figur = random.choice(figuren) if figuren else None
        cow_block = render_cow(text, cow_file=figur)
        inhalt = f"```\n{cow_block}\n```\n"
        (TUERCHEN_DIR / f"{tag}.md").write_text(inhalt, encoding="utf-8")

    strava_claus(f"MUHAHA! 24 Türchen erstellt! Insgesamt erwarten dich {sum(km for _, km in plan)} km (inkl. {ruhetage} Ruhetagen).")


def tuerchen_loeschen():
    geloescht = 0
    for tag in range(1, 25):
        datei = TUERCHEN_DIR / f"{tag}.md"
        if datei.exists() and datei.is_file():
            datei.unlink()
            geloescht += 1
    strava_claus(f"{geloescht} Türchen wurden vernichtet!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Der krasseste Adventskalender")
    parser.add_argument("-d", "--delete", action="store_true", help="Löscht alle 24 Türchen.")
    parser.add_argument("-k", "--kilometer", type=int, default=100, help="Gesamtkilometer (Standard: 100).")
    parser.add_argument("-r", "--ruhetage", type=int, default=6, help="Anzahl Ruhetage (Standard: 6).")
    args = parser.parse_args()
    if args.delete:
        tuerchen_loeschen()
    else:
        ruhetage = max(0, min(23, args.ruhetage))
        tuerchen_generieren(args.kilometer, ruhetage)