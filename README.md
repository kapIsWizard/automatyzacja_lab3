# Automatyzacja Lab 3

Prosty projekt w Pythonie przygotowany jako cwiczenie dobrego repozytorium:
aplikacja CLI, logika w osobnym module, testy, formatowanie, lint oraz CI w
GitHub Actions.

## Quick Start

Wymagania:

- Python 3.12 lub nowszy
- Bash

Utworzenie srodowiska wirtualnego i instalacja zaleznosci:

```bash
bash scripts/create_venv.sh
```

Skrypt instaluje zaleznosci z `requirements.txt`.

Uruchomienie programu:

```bash
.venv/bin/python -m text_tool.cli "Ala ma kota i psa"
```

Przykladowy wynik:

```text
characters: 17
words: 5
sentences: 1
average_word_length: 2.60
```

## Testy, formatowanie i lint

Formatowanie kodu:

```bash
bash scripts/format.sh
```

Sprawdzenie formatowania bez zmian w plikach:

```bash
bash scripts/format_check.sh
```

Uruchomienie lintingu:

```bash
bash scripts/lint.sh
```

Uruchomienie testow:

```bash
bash scripts/test.sh
```

Czyszczenie plikow tymczasowych:

```bash
bash scripts/clean.sh
```

## CI

Pipeline CI znajduje sie w `.github/workflows/python-application.yml`.
Uruchamia sie dla pushy na galezie `main`, `master` i `develop` oraz dla Pull
Requestow kierowanych do `main` albo `master`.

Pipeline wykonuje kolejno:

1. pobranie kodu z repozytorium,
2. ustawienie Pythona 3.12,
3. utworzenie virtualenv i instalacje zaleznosci,
4. sprawdzenie formatowania Blackiem,
5. linting Pylintem,
6. testy Pytestem.

Przed oddaniem zadania uruchom lokalnie:

```bash
bash scripts/format_check.sh
bash scripts/lint.sh
bash scripts/test.sh
```
