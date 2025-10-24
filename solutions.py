"""
solutions.py

Run this script to print answers for Q1 (conceptual), perform Q2 calculations (vectors/lists),
and generate Q3 visualizations (scatter hp vs mpg with trend line, boxplot mpg by cyl, histogram of wt).

Plots are saved into the `plots/` folder in the script directory.
"""

import os
from textwrap import dedent

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# statsmodels provides R datasets like mtcars
import statsmodels.api as sm

PLOTS_DIR = os.path.join(os.path.dirname(__file__), "plots")
os.makedirs(PLOTS_DIR, exist_ok=True)


def q1_print():
    """Print conceptual answers for Q1."""
    q1a = dedent("""
    1) Significance of data science in decision-making

    Data science converts raw data into actionable insights that improve decisions, reduce
    costs, and create competitive advantage. Examples:
    - Healthcare: predictive diagnostics (early sepsis/readmission alerts), personalized
      treatment recommendations, and capacity forecasting for resource planning.
    - Finance: credit scoring, fraud detection, algorithmic trading and customer lifetime
      value models for targeted marketing.
    - Retail & Manufacturing: demand forecasting, dynamic pricing, and predictive
      maintenance.

    Bottom line: it replaces guesswork with reproducible, measurable decisions.
    """)

    q1b = dedent("""
    2) Typical data science process (iterative)

    - Problem definition: translate business need into measurable objectives and metrics.
    - Data collection: gather relevant sources (databases, APIs, sensors).
    - Data cleaning/preprocessing: handle missing values, outliers, conversions.
    - Exploratory Data Analysis: distributions, correlations, visual checks.
    - Feature engineering: create and transform variables using domain knowledge.
    - Modeling: select algorithms, train, and cross-validate.
    - Evaluation: use appropriate metrics, check for fairness and robustness.
    - Interpretation & communication: plots, summaries, and plain-language conclusions.
    - Deployment & monitoring: productionize models and track performance/data drift.

    Each step is necessary to ensure the final model/insight is valid, actionable, and maintainable.
    """)

    print("Q1 — Conceptual answers:\n")
    print(q1a)
    print(q1b)


def q2_compute():
    """Compute Q2 tasks using Python (vectors/lists equivalents).

    Dataset (8 employees):
    E1: X, 34, HR, 50000, Male, 5
    E2: Y, 29, IT, 60000, Female, 3
    E3: Z, 40, Finance,70000, Male, 10
    E4: X, 30, Marketing,80000, Female, 4
    E5: Y, 35, HR, 50000, Male, 2
    E6: Z, 27, IT, 65000, Female, 7
    E7: X, 41, Finance,45000, Male, 9
    E8: Y, 30, Marketing,60000, Female, 6
    """

    df = pd.DataFrame({
        "Emp_ID": ["E1", "E2", "E3", "E4", "E5", "E6", "E7", "E8"],
        "Name": ["X", "Y", "Z", "X", "Y", "Z", "X", "Y"],
        "Age": [34, 29, 40, 30, 35, 27, 41, 30],
        "Dept": ["HR", "IT", "Finance", "Marketing", "HR", "IT", "Finance", "Marketing"],
        "Salary": [50000, 60000, 70000, 80000, 50000, 65000, 45000, 60000],
        "Gender": ["Male", "Female", "Male", "Female", "Male", "Female", "Male", "Female"],
        "Experience": [5, 3, 10, 4, 2, 7, 9, 6],
    })

    print("Q2 — Dataset (first rows):")
    print(df, "\n")

    # (i) Salary vector and average
    salary_vec = df["Salary"].to_numpy()
    mean_salary = salary_vec.mean()
    print(f"(i) Salary vector: {salary_vec}")
    print(f"Average salary = {mean_salary:.2f}\n")

    # (ii) Ages vector min and max
    ages = df["Age"].to_numpy()
    min_age = ages.min()
    max_age = ages.max()
    print(f"(ii) Ages vector: {ages}")
    print(f"Minimum age = {min_age}, Maximum age = {max_age}\n")

    # (iii) Single employee as a list/dict and display
    # Example: E3
    e3 = df.loc[df.Emp_ID == "E3"].iloc[0].to_dict()
    print("(iii) Employee E3 (as dict/list-equivalent):")
    for k, v in e3.items():
        print(f"  {k}: {v}")
    print()

    # (iv) Explanation (printed)
    explain = dedent("""
    (iv) Why lists (dicts) are advantageous over homogeneous arrays:
    - Python lists/dicts can hold mixed types; arrays (numpy) are typically homogeneous.
    - A dict (or dataclass) lets you store structured records with named fields (ID, Name, Age, Salary).
    - Lists/dicts are suitable for complex or hierarchical data; numpy arrays are best for fast numeric operations.
    """)
    print(explain)

    # (v) Mean, standard deviation, and correlation between Salary and Experience
    exp = df["Experience"].to_numpy()
    mean_exp = exp.mean()
    # sample standard deviation: ddof=1
    sd_salary = np.std(salary_vec, ddof=1)
    sd_exp = np.std(exp, ddof=1)
    corr = np.corrcoef(salary_vec, exp)[0, 1]

    print(f"(v) mean(salary) = {mean_salary:.2f}, sd(salary) = {sd_salary:.2f}")
    print(f"    mean(experience) = {mean_exp:.2f}, sd(experience) = {sd_exp:.2f}")
    print(f"    correlation(salary, experience) = {corr:.4f}\n")

    return df


def q3_plots():
    """Generate Q3 visualizations using mtcars dataset and save to plots/ directory."""
    # Load mtcars from R datasets via statsmodels
    mtcars = sm.datasets.get_rdataset("mtcars", "datasets").data

    # Ensure columns exist and are named as in R
    # mtcars columns: mpg, cyl, disp, hp, drat, wt, qsec, vs, am, gear, carb
    print("Q3 — using mtcars dataset (first rows):")
    print(mtcars.head(), "\n")

    sns.set(style="whitegrid")

    # (i) Scatter plot: hp vs mpg with trend line
    plt.figure(figsize=(8, 6))
    sns.regplot(data=mtcars, x="hp", y="mpg", scatter_kws={"s": 40, "color": "steelblue"}, line_kws={"color": "darkred"})
    plt.title("MPG vs Horsepower (hp)")
    plt.xlabel("Horsepower (hp)")
    plt.ylabel("Miles per Gallon (mpg)")
    scatter_path = os.path.join(PLOTS_DIR, "mpg_vs_hp_python.png")
    plt.savefig(scatter_path, dpi=300, bbox_inches="tight")
    plt.close()

    # (ii) Boxplot: mpg by cyl
    plt.figure(figsize=(6, 5))
    sns.boxplot(x=mtcars["cyl"].astype(int), y=mtcars["mpg"], palette="Pastel1")
    plt.title("Distribution of MPG by Cylinder Count")
    plt.xlabel("Number of cylinders")
    plt.ylabel("Miles per Gallon (mpg)")
    box_path = os.path.join(PLOTS_DIR, "mpg_by_cyl_python.png")
    plt.savefig(box_path, dpi=300, bbox_inches="tight")
    plt.close()

    # (iii) Histogram: wt (choose binwidth via bins)
    plt.figure(figsize=(6, 4))
    sns.histplot(mtcars["wt"], bins=10, kde=False, color="skyblue")
    plt.title("Histogram of Car Weights (wt, 1000 lbs)")
    plt.xlabel("Weight (1000 lbs)")
    plt.ylabel("Count")
    hist_path = os.path.join(PLOTS_DIR, "hist_wt_python.png")
    plt.savefig(hist_path, dpi=300, bbox_inches="tight")
    plt.close()

    print(f"Plots saved to: {PLOTS_DIR}")
    print(f" - scatter (mpg vs hp): {scatter_path}")
    print(f" - boxplot (mpg by cyl): {box_path}")
    print(f" - histogram (wt): {hist_path}\n")

    # Short interpretations printed
    print("Interpretations:")
    print(" - Scatter (mpg vs hp): typically shows a negative relationship; higher hp → lower mpg.")
    print(" - Boxplot (mpg by cyl): compares mpg distributions for 4/6/8 cylinders; medians and spread differ.")
    print(" - Histogram (wt): shows distribution and potential skew/outliers for car weights.")


def main():
    q1_print()
    df = q2_compute()
    q3_plots()


if __name__ == "__main__":
    main()
