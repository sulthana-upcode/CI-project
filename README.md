# greeter

A small Python command-line app that prints a friendly greeting.

## Run

From the repository root, set `PYTHONPATH` to `src` before running the app.

macOS/Linux:

```sh
PYTHONPATH=src python -m greeter
PYTHONPATH=src python -m greeter Ada
```

Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"
python -m greeter
python -m greeter Ada
```

## Tests

```sh
python -m unittest discover -s tests -v
```

## Linting

Pylint checks the source and test files for common errors and code quality issues. Install the development dependency and run the same check used by GitHub Actions:

```sh
python -m pip install -r requirements-dev.txt
python -m pylint src/greeter/greet.py tests/test_greet.py
```
