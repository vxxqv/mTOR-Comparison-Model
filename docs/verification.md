# Verify the project and inspect an example

## Install and check

From the repository root, use Python 3.12. A fresh virtual environment keeps the check independent of other projects.

```bash
python -m venv .venv
# macOS or Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The check runs the model with a noninteractive plotting backend and opens each of the five generated PNGs.

## Example

Run `python mtor_ltp_simulation.py` from a disposable checkout and compare its five chart filenames with the README.

Interpret the plots as illustrative model output. Include the working directory and command when reporting a problem.

For the full workflow and project context, see the [README](../README.md).
