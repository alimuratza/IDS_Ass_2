# IDS Assignment — Solutions (Python)

This folder contains Python solutions for the assignment questions shown in the attached PDF. The project provides:

- `solutions.py`: a runnable script that prints conceptual answers (Q1), computes vector/list tasks (Q2) and generates plots for the car dataset (Q3).
- `requirements.txt`: Python dependencies used by the script.
- `plots/`: output directory created by the script where PNG plots are saved.

How to run
----------
1. Create and activate a virtual environment (recommended):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the script:

```bash
python solutions.py
```

After running, the script will print answers for Q1 and Q2 to the console and save three plot PNGs (scatter, boxplot, histogram) into a `plots/` directory.

Notes
-----
- The script fetches the `mtcars` dataset from R's datasets via `statsmodels` so no external CSV is required.
- If you prefer to use `seaborn`'s built-in datasets instead of `mtcars`, modify the script accordingly.

License: CC0 — feel free to import this directory into GitHub as a repository or subfolder.