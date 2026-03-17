# Projekt MV1 - persönliches Spaßprojekt

Ein kleines Python-Projekt, das aus einer Excel-Datei ein Live-Diagramm erstellt,
es auf ein Hintergrundbild legt und automatisch als Windows-Wallpaper setzt.

Ziel: Einfach ein bisschen Motorsport-Nerding und Spaß am Automatisieren.

## Was macht das Script?

- liest Daten aus `data.xlsx` (Sheet: `2025_WM_Py_exp`)
- erstellt ein Gap-Diagramm mit Matplotlib
- legt das Diagramm auf `mv1_55.png`
- speichert das Ergebnis als `mv1_live.png`
- setzt das neue Bild als Desktop-Hintergrund
- prüft regelmäßig, ob sich die Excel-Datei geändert hat

## Voraussetzungen

- Windows
- Python 3.10+
- Benötigte Pakete:
	- pandas
	- matplotlib
	- pillow
	- openpyxl

Installation:

```bash
pip install pandas matplotlib pillow openpyxl
```

## Projektstruktur

```text
Projekt_MV1/
|- max_comeback_wallpaper.py
|- automate.bat
|- data.xlsx
|- mv1_55.png
|- README.md
```

## Start

```bash
python max_comeback_wallpaper.py
```

Das Script läuft in einer Schleife und aktualisiert das Wallpaper automatisch,
sobald sich die Excel-Datei ändert.

Beenden mit `Strg + C`.

## Hinweis

Dieses Repo ist ein persönliches Spaßprojekt. Nicht super formal, aber mit Liebe gebaut.
