#!/usr/bin/env python3
"""
Mažas AI pokalbių botas — Arijus Beržinskas
-------------------------------------------
Paprastas Python pokalbių botas, veikiantis terminale.

Ką jis moka:
- pasisveikinti ir įsiminti vartotojo vardą
- atsakyti į kelis dažnus klausimus (kas tu, kaip sekasi, pagalba...)
- pasakyti laiką ir datą
- papasakoti juoką
- suskaičiuoti paprastą veiksmą, pvz. "kiek yra 2 + 3"
- išmokti naują atsakymą: jei ko nežino, paklausia,
  kaip atsakyti kitą kartą, ir išsaugo tai faile responses.json

Paleidimas:
    python3 chatbot.py

Jokių papildomų bibliotekų nereikia — tik Python 3.
"""

import json
import os
import random
import re
from datetime import datetime

RESPONSES_FILE = os.path.join(os.path.dirname(__file__), "responses.json")

JUOKAI = [
    "Kodėl programuotojas nemėgsta gamtos? Nes ten per daug bug'ų.",
    "Kodėl kompiuteris nuėjo pas gydytoją? Nes turėjo virusą.",
    "Kodėl Python programuotojai nešioja akinius? Nes nemato C.",
]

ATSISVEIKINIMAI = ["viso", "iki", "ate", "bye", "viso gero", "iki pasimatymo"]


def load_learned_responses():
    """Perskaito išmoktus atsakymus iš responses.json, jei toks yra."""
    if not os.path.exists(RESPONSES_FILE):
        return {}
    try:
        with open(RESPONSES_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, dict) else {}
    except (json.JSONDecodeError, OSError):
        return {}


def save_learned_responses(responses):
    """Išsaugo išmoktus atsakymus į responses.json."""
    with open(RESPONSES_FILE, "w", encoding="utf-8") as f:
        json.dump(responses, f, ensure_ascii=False, indent=2)


def skaiciuoti(tekstas):
    """Jei žinutėje yra paprastas veiksmas, pvz. '2 + 3', jį suskaičiuoja."""
    match = re.search(r"(-?\d+(?:\.\d+)?)\s*([+\-*/])\s*(-?\d+(?:\.\d+)?)", tekstas)
    if not match:
        return None
    a, veiksmas, b = float(match.group(1)), match.group(2), float(match.group(3))
    if veiksmas == "+":
        rezultatas = a + b
    elif veiksmas == "-":
        rezultatas = a - b
    elif veiksmas == "*":
        rezultatas = a * b
    elif veiksmas == "/":
        if b == 0:
            return "Dalyba iš nulio negalima."
        rezultatas = a / b
    else:
        return None
    if rezultatas == int(rezultatas):
        rezultatas = int(rezultatas)
    return f"Tai yra {rezultatas}."


def atsakyti(tekstas, vardas, ismokti):
    """Grąžina boto atsakymą į vartotojo žinutę."""
    mazas = tekstas.lower().strip()

    if any(zodis in mazas for zodis in ATSISVEIKINIMAI):
        return None  # signalas baigti pokalbį

    if "labas" in mazas or "sveikas" in mazas or "sveiki" in mazas or "hello" in mazas or "hi" in mazas:
        return f"Labas{', ' + vardas if vardas else ''}! Kuo galiu padėti? Parašyk „pagalba“, jei nori pamatyti, ką moku."

    if "kaip sekasi" in mazas or "kaip tau" in mazas:
        return "Man sekasi gerai — aš tik kodas, bet šiandien veikiu be klaidų. O tau?"

    if "kas tu" in mazas or "kuo tu" in mazas:
        return "Aš mažas pokalbių botas, parašytas su Python. Moku pasisveikinti, pasakyti laiką, papasakoti juoką ir išmokti naujų atsakymų."

    if "pagalba" in mazas or "help" in mazas:
        return ("Moku: pasisveikinti, pasakyti laiką („kiek valandų“), "
                "datą („kokia data“), papasakoti juoką („papaskok juoką“), "
                "suskaičiuoti („kiek yra 2 + 3“) ir išmokti naują atsakymą.")

    if "kiek valand" in mazas or "koks laikas" in mazas:
        return f"Dabar yra {datetime.now().strftime('%H:%M')}."

    if "kokia data" in mazas or "kokia diena" in mazas:
        return f"Šiandien yra {datetime.now().strftime('%Y-%m-%d')}."

    if "juok" in mazas:
        return random.choice(JUOKAI)

    if "ačiū" in mazas or "dekui" in mazas or "dėkui" in mazas:
        return "Prašom! Smagu padėti."

    if "kiek yra" in mazas:
        rezultatas = skaiciuoti(mazas)
        if rezultatas:
            return rezultatas

    # Išmokti atsakymai
    if mazas in ismokti:
        return ismokti[mazas]

    return ""  # nežinau — pagrindinė funkcija paklaus, kaip atsakyti


def main():
    print("Sveiki! Aš mažas AI pokalbių botas. Rašyk „viso“, kai norėsi baigti.")
    ismokti = load_learned_responses()
    vardas = ""

    vardas_input = input("Pirmiausia, kaip tave vadinti? ").strip()
    if vardas_input:
        vardas = vardas_input
        print(f"Malonu susipažinti, {vardas}!")

    while True:
        try:
            zinute = input("Tu: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBotas: Viso gero!")
            break

        if not zinute:
            continue

        atsakymas = atsakyti(zinute, vardas, ismokti)

        if atsakymas is None:
            print("Botas: Viso gero!")
            break

        if atsakymas:
            print(f"Botas: {atsakymas}")
            continue

        # Nežinau atsakymo — mokausi iš vartotojo
        print("Botas: To dar nežinau. Kaip turėčiau atsakyti kitą kartą?")
        naujas = input("Išmokyk mane (arba palik tuščią): ").strip()
        if naujas:
            ismokti[zinute.lower().strip()] = naujas
            save_learned_responses(ismokti)
            print("Botas: Ačiū, išmokau! Kitą kartą jau žinosiu.")
        else:
            print("Botas: Gerai, gal kitą kartą.")


if __name__ == "__main__":
    main()
