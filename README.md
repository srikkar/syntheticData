# Synthetic COBOL Copybook Generator

A small utility that uses Google's Gemini (via `langchain_google_genai`) to generate realistic COBOL copybook samples. The repository includes a few generated copybooks in the `copybooks/` folder and a `main.py` script to create more.

## Overview

- `main.py` asynchronously generates COBOL copybooks using a Gemini model and saves them to the `copybooks/` directory.
- Configuration options are defined at the top of `main.py`:
  - `NUM_SAMPLES` — total number of copybooks to generate.
  - `BATCH_SIZE` — how many requests are sent concurrently in each batch.
  - `OUTPUT_DIR` — output folder (defaults to `copybooks`).

## What the script does

- Uses a few-shot example copybook and a prompt template to ask the model to create new, realistic copybooks.
- Writes each generated copybook to `copybooks/COPYBOOK-####.cpy`.

## Requirements

- Python 3.11 (project `.python-version` indicates 3.11).
- A Google API / Gemini API key exposed as an environment variable (see below).
- The project depends on `langchain_google_genai` and `langchain_core` packages (installed via `pip`).

A minimal `pyproject.toml` is present in the repo; use a virtual environment and install dependencies into it.

## Local setup (macOS / Linux)

1. Open a terminal and cd to the project root:

```bash
cd ./syntheticData
```

2. Create and activate a virtual environment (using venv):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Upgrade pip and install dependencies (adjust package names if you're using a lockfile or poetry):

```bash
python -m pip install --upgrade pip
# If you have a requirements file, use: pip install -r requirements.txt
# Otherwise install the minimal runtime packages:
python -m pip install langchain-google-genai langchain-core
```

4. Set your Gemini/Google API key in the environment (example for macOS / Linux):

```bash
# replace YOUR_API_KEY with your real key
export GOOGLE_API_KEY=YOUR_API_KEY
```

5. Run the generator:

```bash
python main.py
```

The generated copybooks will be saved to the `copybooks/` directory.

## Local setup (Windows - PowerShell)

1. Open PowerShell and cd to the project root:

```powershell
cd C:\path\to\syntheticData
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, you can temporarily allow it (run as Administrator):

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

3. Upgrade pip and install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install langchain-google-genai langchain-core
```

4. Set the environment variables in PowerShell (replace YOUR_API_KEY):

```powershell
$env:GOOGLE_API_KEY = 'YOUR_API_KEY'
```

5. Run the generator:

```powershell
python main.py
```

```bash
python -m pip install virtualenv
python -m virtualenv .venv
# then activate as shown above
```

## How to run `main.py` and change generation settings

- By default `main.py` reads the configuration variables at the top of the file. Open `main.py` and edit these values before running if you want to change them:

```python
NUM_SAMPLES = 10
BATCH_SIZE = 2
OUTPUT_DIR = "copybooks"
```

- NUM_SAMPLES controls how many copybooks will be produced. Increase for more output; be mindful of API usage and cost.
- BATCH_SIZE controls concurrency when calling the API. Larger values run more requests in parallel and can be faster, but may hit rate limits or increase memory usage.

Suggested adjustments:
- For quick tests: set `NUM_SAMPLES=2` and `BATCH_SIZE=1`.
- For a larger run: set `NUM_SAMPLES=100` and `BATCH_SIZE=8` (monitor for rate limits).

## Environment variables and secrets

- Do NOT commit your API keys to source control. The repository `.gitignore` already excludes `.env` and `copybooks/`.
- You can store keys in a `.env` file for local development (example `.env` in the repo), and load them with a tool like `python-dotenv` or your shell.

## Troubleshooting

- If you see import errors for `langchain_google_genai` or `langchain_core`, ensure you installed the correct packages into the activated virtual environment.
- If Gemini rejects the request, check your API key and any quota/permission restrictions in the Google Cloud console.
- If the output files are empty or malformed, open the generated `.cpy` files and inspect the model response. You can also add debug prints in `main.py`.

## License and notes

This repository is a small utility for generating sample COBOL copybooks for testing and demonstration. Use generated outputs responsibly; the model output may contain patterns similar to its training data.

---

If you'd like, I can also:
- Add a `requirements.txt` for pinned versions.
- Add a small CLI wrapper to change `NUM_SAMPLES` and `BATCH_SIZE` via arguments/flags.
- Add a git commit with the new README.
