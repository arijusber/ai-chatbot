# Mažas AI pokalbių botas su Python

Paprastas terminalo pokalbių botas, parašytas su Python (tik standartinė biblioteka, jokių papildomų priklausomybių).

## Paleidimas

```bash
python3 chatbot.py
```

## Ką botas moka

- Pasisveikinti ir įsiminti vartotojo vardą
- Atsakyti į dažnus klausimus: kas jis toks, kaip sekasi, pagalba
- Pasakyti laiką ir datą
- Papasakoti juoką
- Suskaičiuoti paprastą veiksmą, pvz. `kiek yra 2 + 3`
- Išmokti naują atsakymą: jei ko nežino, paklausia vartotojo ir išsaugo atsakymą faile `responses.json`, kad kitą kartą jau žinotų

## Kaip tai veikia

- `chatbot.py` — visa boto logika: žinutės apdorojimas, paprasti ketinimai, skaičiavimas su reguliariąja išraiška (`re`), laikas ir data (`datetime`)
- `responses.json` — automatiškai sukuriamas failas su išmoktais atsakymais (JSON formatas)
- Jokių išorinių API raktų nereikia

## Pavyzdys

```
Tu: Labas
Botas: Labas, Arijau! Kuo galiu padėti?
Tu: kiek yra 12 + 8
Botas: Tai yra 20.
Tu: papasakok juoką
Botas: Kodėl programuotojas nemėgsta gamtos? Nes ten per daug bug'ų.
```

## Autorius

Arijus Beržinskas — projektas paruoštas kaip mokymosi / portfolio pavyzdys kandidatuojant į Junior Developer (Python & AI) pareigas.
