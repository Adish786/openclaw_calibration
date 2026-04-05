# OpenClaw Calibration - Case 02: A Lovely Research Travel

This project simulates Charles Hathaway's expedition planning for a research trip to Fernando de Noronha.
It is organized into five phases:

- Legal
- Logistics
- Health
- Communications
- Language

The project runs in mock mode by default, so you can install and test it locally without external API keys.

## Requirements

- Python 3.13 or newer is recommended
- PowerShell on Windows, or a compatible terminal on macOS/Linux

## Installation

1. Clone or open the project folder.
2. Create and activate a virtual environment:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, run this once in an elevated PowerShell window:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

3. Upgrade pip and install dependencies:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Configuration

The project works in mock mode without secrets. If you want to keep local settings in one place:

1. Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

2. Edit `.env` only if you later add real integrations.

Current mock setup does not require any API keys.

## Run The Project

Run the command-line workflow:

```powershell
python -m src.main --phase all
```

You can also run one phase at a time:

```powershell
python -m src.main --phase legal
python -m src.main --phase logistics
python -m src.main --phase health
python -m src.main --phase comms
python -m src.main --phase language
```

Optional flags:

- `--output <file>` writes the legal phase result to JSON
- `--interactive` runs the pronunciation loop in the language phase

## Run The Web App

This project also includes a small Flask UI in `app.py`.

Start it with:

```powershell
python app.py
```

Then open this address in your browser:

```text
http://127.0.0.1:5000
```

You can also use `http://localhost:5000`.

The app runs locally on port `5000` by default.

## Test The Project

Run the automated tests:

```powershell
python -m pytest -q
```

If `pytest` is not on your PATH, use:

```powershell
.venv\Scripts\python -m pytest -q
```

## Project Layout

- `src/` - application code
- `config/` - project settings and data directory paths
- `data/` - generated or source data used by the project
- `tests/` - automated test cases
- `scripts/` - helper scripts

## Notes

- The code is designed to work offline in mock mode.
- Some modules create files inside `data/raw`, `data/processed`, `data/models`, and `data/language` automatically if they do not exist.
- If you are running this on a new machine, start with the test command above to confirm the environment is correct.
