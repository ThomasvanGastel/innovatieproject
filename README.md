# Notes CLI

Een eenvoudige command line applicatie voor het beheren van notities, gebouwd in Python.

## Installatie

Geen externe packages nodig. Alleen Python 3.10+ is vereist.

```bash
git clone <repo-url>
cd notes_app
```

## Gebruik

Alle commando's worden uitgevoerd via `python notes.py <commando>`.

### Notitie toevoegen

```bash
python notes.py add -t "Titel" -b "Inhoud van de notitie"
```

### Alle notities bekijken

```bash
python notes.py list
```

### Één notitie openen

```bash
python notes.py view <id>
```

### Notitie verwijderen

```bash
python notes.py delete <id>
```

### Help

```bash
python notes.py help
```

## Voorbeelden

```bash
python notes.py add -t "Boodschappen" -b "Melk, brood, kaas"
python notes.py add -t "Meeting notes" -b "Besproken: Q3 planning en deadlines"
python notes.py list
python notes.py view 1
python notes.py delete 2
```

## Projectstructuur

```
notes_app/
├── notes.py      # Entry point – start de applicatie
├── cli.py        # CLI-laag – verwerkt commando's en toont output
├── logic.py      # Logica-laag – toevoegen, tonen, verwijderen
├── storage.py    # Opslaglaag – lezen en schrijven van notes.json
├── models.py     # Datamodel – structuur van een notitie
├── notes.json    # Opslag (automatisch aangemaakt)
└── README.md     # Deze documentatie
```

## Architectuur

De applicatie is opgebouwd in vier lagen met gescheiden verantwoordelijkheden:

| Laag | Bestand | Verantwoordelijkheid |
|------|---------|----------------------|
| CLI-laag | `cli.py` | Verwerkt commando's, parseert argumenten, toont output |
| Logica-laag | `logic.py` | Bevat de kernfunctionaliteit (add, list, view, delete) |
| Opslaglaag | `storage.py` | Leest en schrijft `notes.json` |
| Datamodel | `models.py` | Definieert de structuur van een notitie |

## Datamodel

Elke notitie wordt opgeslagen als een JSON-object:

```json
{
  "id": 1,
  "title": "Boodschappen",
  "body": "Melk, brood, kaas",
  "date": "2025-05-14 10:30"
}
```

## Foutafhandeling

- Onbekend commando → foutmelding + verwijzing naar help
- Ontbrekende verplichte vlaggen → gebruiksuitleg
- Niet-bestaand notitie-id → duidelijke foutmelding
- Corrupte of ontbrekende `notes.json` → automatisch herstel (lege lijst)
