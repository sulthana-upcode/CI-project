[![Tests](https://github.com/sulthana-upcode/CI-project/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/sulthana-upcode/CI-project/actions/workflows/tests.yml)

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

## Pull requests and CI

Create a branch, commit your changes, and open a pull request targeting `main`. Review the diff and feedback, then update the branch as needed. Run the tests and lint checks described above before requesting review.

GitHub Actions runs the checks when changes are pushed to `main` or `testgreet`. To run them manually, open the repository's **Actions** tab, select the **Tests** workflow, click **Run workflow**, choose a branch, and confirm with **Run workflow**. Check the resulting Actions run for its status.

The workflow does not run automatically on pull requests, so review the local check results before merging.

### Downloading test output

The workflow saves verbose unittest output in `test-output.txt` and uploads it as the `test-output` artifact, including when the test step fails. To access it, open the workflow run in the repository's **Actions** tab, then download **test-output** from the **Artifacts** section on the run summary page. Unzip the downloaded file and open `test-output.txt` to review the test results while debugging.

### Failure email notifications

The workflow sends an email when a step fails, including linting or testing. It uses `dawidd6/action-send-mail` and SMTP credentials. Add these as **repository Actions secrets** under **Settings → Secrets and variables → Actions**:

| Secret | Value |
| --- | --- |
| `SMTP_SERVER` | Your email provider's SMTP server address |
| `SMTP_PORT` | The SMTP port for your provider |
| `SMTP_USERNAME` | SMTP account username (also used as the sender address) |
| `SMTP_PASSWORD` | SMTP password or provider-issued app password |
| `EMAIL_TO` | Email address that should receive failure alerts |

The email includes the repository, branch, commit, and a link to the failed Actions run. GitHub's account email setting alone does not provide SMTP credentials; get the SMTP details and any required app password from your email provider.
