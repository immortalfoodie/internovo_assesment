# Alpha 2BHK Campaign Optimisation

A short campaign review and monitoring dashboard for the Alpha 2BHK campaign. The project includes the assessment data, a Python script that prints review flags, and a standalone HTML dashboard.

## Project files

- `index.html` — campaign summary, diagnosis, prioritized recommendations, approval filter, and daily flags.
- `flags.py` — prints a flag for days with CPQL above ₹3,000 and for days with leads pending review. It does not change campaign settings or lead records.
- `task_alpa_2bhk_daily.csv` — daily campaign metrics used by the script.
- `Growth Ops Intern Campaign optimisation task (30 min).pdf` — original task brief.

## Run the flag script

Run from the project directory:

```powershell
python flags.py
```

The script reads `task_alpa_2bhk_daily.csv` from the current directory and prints matching flags.

## View the dashboard

Open `index.html` in a browser. It works as a standalone page and requires no installation or hosting.

The dashboard displays the supplied three-day figures and flags. The recommendations distinguish changes needing senior approval; any change to spend or a live campaign needs approval from Aarti, Marketing Head.
