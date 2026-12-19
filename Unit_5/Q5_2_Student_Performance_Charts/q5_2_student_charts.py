"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 5
Question Number: 5.2
Title: Multi-Chart Student Performance Report (Pandas + Matplotlib)
"""

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")  # headless backend: save PNGs, no display needed
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).parent
SUBJECTS = ["Maths", "Physics", "Chemistry", "English", "Computer"]


def build_student_data():
    """Create marks for 22 students in 5 subjects (deterministic)."""
    rng = np.random.default_rng(42)  # fixed seed -> same data every run
    names = [f"Student_{i:02d}" for i in range(1, 23)]  # 22 students

    # Marks out of 100: each student has an overall level (ability),
    # plus a smaller random variation per subject. Kept inside 20..98.
    ability = rng.normal(loc=0, scale=15, size=(len(names), 1))
    subject_noise = rng.normal(loc=0, scale=10,
                               size=(len(names), len(SUBJECTS)))
    marks = 66 + ability + subject_noise
    marks = np.clip(np.round(marks), 20, 98).astype(int)

    df = pd.DataFrame(marks, columns=SUBJECTS)
    df.insert(0, "Student", names)
    return df


def add_results(df):
    """Add Total, Percentage and Grade columns."""
    df["Total"] = df[SUBJECTS].sum(axis=1)
    df["Percentage"] = (df["Total"] / (len(SUBJECTS) * 100) * 100).round(2)
    df["Grade"] = df["Percentage"].apply(grade_for)
    return df


def grade_for(percentage):
    """Grade categories: A >= 85, B >= 70, C >= 55, D >= 40, else F."""
    if percentage >= 85:
        return "A"
    if percentage >= 70:
        return "B"
    if percentage >= 55:
        return "C"
    if percentage >= 40:
        return "D"
    return "F"


def save_bar_chart(subject_averages):
    """(a) Coloured bar chart of average marks per subject, with labels."""
    colours = ["#4C72B0", "#55A868", "#C44E52", "#8172B2", "#CCB974"]
    fig, ax = plt.subplots(figsize=(9, 5.5))
    bars = ax.bar(subject_averages.index, subject_averages.values,
                  color=colours, edgecolor="black", linewidth=0.6)

    # Value label on top of every bar.
    for bar, value in zip(bars, subject_averages.values):
        ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 1,
                f"{value:.1f}", ha="center", va="bottom", fontsize=10)

    ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
    ax.set_xlabel("Subject")
    ax.set_ylabel("Average marks (out of 100)")
    ax.set_ylim(0, 100)
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(bars, subject_averages.index, title="Subject", loc="upper right")
    fig.tight_layout()

    path = BASE_DIR / "chart_bar_subject_averages.png"
    fig.savefig(path, dpi=200)
    plt.close(fig)
    return path


def save_pie_chart(grade_counts):
    """(b) Pie chart of grade distribution, top slice exploded."""
    # Keep a fixed A, B, C, D, F order (only grades that occur).
    order = [g for g in ["A", "B", "C", "D", "F"] if g in grade_counts.index]
    counts = grade_counts[order]
    colours = {"A": "#2ca02c", "B": "#4C72B0", "C": "#ff7f0e",
               "D": "#d62728", "F": "#7f7f7f"}

    # Explode (pull out) the largest / top slice.
    explode = [0.08 if value == counts.max() else 0 for value in counts.values]

    fig, ax = plt.subplots(figsize=(8, 6))
    wedges, _texts, autotexts = ax.pie(
        counts.values,
        labels=[f"Grade {g}" for g in counts.index],
        colors=[colours[g] for g in counts.index],
        explode=explode,
        autopct="%1.1f%%",
        startangle=90,
        shadow=True,
        wedgeprops={"edgecolor": "white", "linewidth": 1.5},
    )
    for text in autotexts:
        text.set_color("white")
        text.set_fontweight("bold")

    ax.set_title("Grade Distribution (Percentage of Students)",
                 fontsize=14, fontweight="bold")
    ax.legend(wedges,
              [f"Grade {g}: {c} student(s)" for g, c in counts.items()],
              title="Grade", loc="center left", bbox_to_anchor=(1, 0.5))
    fig.tight_layout()

    path = BASE_DIR / "chart_pie_grade_distribution.png"
    fig.savefig(path, dpi=200, bbox_inches="tight")
    plt.close(fig)
    return path


def save_histogram(percentages):
    """(c) Histogram of overall percentages."""
    fig, ax = plt.subplots(figsize=(9, 5.5))
    counts, bins, patches = ax.hist(percentages, bins=8, color="#4C72B0",
                                   edgecolor="black", linewidth=0.6,
                                   label="Students")

    # Mean line helps read the distribution.
    mean_value = percentages.mean()
    ax.axvline(mean_value, color="red", linestyle="--", linewidth=1.5,
               label=f"Mean = {mean_value:.1f}%")

    ax.set_title("Distribution of Overall Percentages",
                 fontsize=14, fontweight="bold")
    ax.set_xlabel("Overall percentage (%)")
    ax.set_ylabel("Number of students")
    ax.grid(axis="y", linestyle="--", alpha=0.6)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right")
    fig.tight_layout()

    path = BASE_DIR / "chart_histogram_percentages.png"
    fig.savefig(path, dpi=200)
    plt.close(fig)
    return path


def main():
    pd.set_option("display.width", 120)
    pd.set_option("display.max_columns", None)

    df = add_results(build_student_data())

    print("=== Q5.2 Student Performance Report ===")
    print(f"\nStudents: {len(df)}   Subjects: {', '.join(SUBJECTS)}")
    print("\nStudent marks, total, percentage and grade:")
    print(df.to_string(index=False))

    csv_path = BASE_DIR / "student_marks.csv"
    df.to_csv(csv_path, index=False)
    print(f"\nSaved student data to: {csv_path.name}")

    subject_averages = df[SUBJECTS].mean().round(2)
    print("\nSubject averages (out of 100):")
    print(subject_averages.to_string())

    print("\nSubject summary (describe):")
    print(df[SUBJECTS].describe().round(2).to_string())

    grade_counts = df["Grade"].value_counts().sort_index()
    print("\nGrade distribution (count):")
    print(grade_counts.to_string())
    print("\nGrade distribution (percentage):")
    print((grade_counts / len(df) * 100).round(2).to_string())

    top = df.loc[df["Percentage"].idxmax()]
    print(f"\nTop student: {top['Student']} - {top['Percentage']:.2f}% "
          f"(Grade {top['Grade']}, Total {int(top['Total'])}/500)")
    print(f"Class average percentage: {df['Percentage'].mean():.2f}%")

    # Generate and save the three charts.
    chart_paths = [
        save_bar_chart(subject_averages),
        save_pie_chart(grade_counts),
        save_histogram(df["Percentage"]),
    ]
    print("\nCharts saved (dpi=200):")
    for path in chart_paths:
        print(f"  {path.name} ({path.stat().st_size} bytes)")

    print("\nDone.")


if __name__ == "__main__":
    # Normal run and --demo both run the same demonstration.
    if "--demo" in sys.argv:
        print("[demo mode]")
    main()
