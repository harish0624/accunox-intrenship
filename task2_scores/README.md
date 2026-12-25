# Task 2: Student Scores Chart

This script reads student scores from a local JSON endpoint, skips records that
do not contain a valid score, calculates the average, and creates a bar chart.

## Run it

Install the Python packages from the repository root:

```powershell
python -m pip install -r requirements.txt
```

The script expects the JSON at `http://127.0.0.1:8000/scores.json`. Start a
small local server from this folder:

```powershell
python -m http.server 8000 --directory data
```

In another terminal, run the script from this folder:

```powershell
python scores.py
```

The chart is saved as `scores.png`. Scores must be numbers from 0 to 100;
malformed records and invalid scores are reported in the terminal.
