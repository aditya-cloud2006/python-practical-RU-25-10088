"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 4
Question Number: Q4.2
Title: Structured Data ETL Pipeline (CSV -> JSON/XML/HTML)
"""

import csv
import html
import json
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path

# All files are created next to this script, whatever the current folder is.
BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "students.csv"
JSON_FILE = BASE_DIR / "students.json"
XML_FILE = BASE_DIR / "students.xml"
HTML_FILE = BASE_DIR / "report.html"

# Students with a score at or above this value pass the filter.
SCORE_THRESHOLD = 75

# Fixed sample data, so the output is the same on every run.
# Columns: ID, Name, Branch, Score, Status
SAMPLE_STUDENTS = [
    {"ID": 1, "Name": "Aditya", "Branch": "CSE", "Score": 92, "Status": "Pass"},
    {"ID": 2, "Name": "Raunak", "Branch": "CSE", "Score": 85, "Status": "Pass"},
    {"ID": 3, "Name": "Akshat", "Branch": "ECE", "Score": 78, "Status": "Pass"},
    {"ID": 4, "Name": "Priya", "Branch": "CSE", "Score": 95, "Status": "Pass"},
    {"ID": 5, "Name": "Rahul", "Branch": "ME", "Score": 64, "Status": "Pass"},
    {"ID": 6, "Name": "Sneha", "Branch": "ECE", "Score": 88, "Status": "Pass"},
    {"ID": 7, "Name": "Amit", "Branch": "ME", "Score": 45, "Status": "Fail"},
    {"ID": 8, "Name": "Kavita", "Branch": "CSE", "Score": 81, "Status": "Pass"},
    {"ID": 9, "Name": "Vikash", "Branch": "ECE", "Score": 59, "Status": "Pass"},
    {"ID": 10, "Name": "Anjali", "Branch": "ME", "Score": 90, "Status": "Pass"},
    {"ID": 11, "Name": "Rohan", "Branch": "CSE", "Score": 38, "Status": "Fail"},
    {"ID": 12, "Name": "Neha", "Branch": "ECE", "Score": 76, "Status": "Pass"},
]


def create_csv():
    """Extract step 1: write the sample student records to a CSV file."""
    fieldnames = ["ID", "Name", "Branch", "Score", "Status"]
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(SAMPLE_STUDENTS)


def read_csv():
    """Extract step 2: read the CSV back and convert numbers to int."""
    students = []
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            students.append(
                {
                    "ID": int(row["ID"]),
                    "Name": row["Name"],
                    "Branch": row["Branch"],
                    "Score": int(row["Score"]),
                    "Status": row["Status"],
                }
            )
    return students


def compute_statistics(students):
    """Transform step: summary statistics and threshold filtering."""
    scores = [student["Score"] for student in students]
    branch_counts = Counter(student["Branch"] for student in students)
    filtered = [s for s in students if s["Score"] >= SCORE_THRESHOLD]

    return {
        "total_records": len(students),
        "mean_score": round(sum(scores) / len(scores), 2),
        "min_score": min(scores),
        "max_score": max(scores),
        "count_per_branch": dict(sorted(branch_counts.items())),
        "filtered": filtered,
    }


def export_json(students, stats):
    """Load step: write formatted JSON with statistics + filtered records."""
    data = {
        "summary": {
            "total_records": stats["total_records"],
            "mean_score": stats["mean_score"],
            "min_score": stats["min_score"],
            "max_score": stats["max_score"],
            "count_per_branch": stats["count_per_branch"],
            "score_threshold": SCORE_THRESHOLD,
            "filtered_count": len(stats["filtered"]),
        },
        "filtered_students": stats["filtered"],
        "all_students": students,
    }
    with open(JSON_FILE, "w", encoding="utf-8") as json_file:
        json.dump(data, json_file, indent=4)


def export_xml(stats):
    """Load step: write structured XML for the filtered records."""
    root = ET.Element("students")
    summary = ET.SubElement(root, "summary")
    ET.SubElement(summary, "total_records").text = str(stats["total_records"])
    ET.SubElement(summary, "mean_score").text = str(stats["mean_score"])
    ET.SubElement(summary, "min_score").text = str(stats["min_score"])
    ET.SubElement(summary, "max_score").text = str(stats["max_score"])
    ET.SubElement(summary, "score_threshold").text = str(SCORE_THRESHOLD)

    filtered_element = ET.SubElement(root, "filtered_students")
    for student in stats["filtered"]:
        student_element = ET.SubElement(
            filtered_element, "student", {"id": str(student["ID"])}
        )
        ET.SubElement(student_element, "name").text = student["Name"]
        ET.SubElement(student_element, "branch").text = student["Branch"]
        ET.SubElement(student_element, "score").text = str(student["Score"])
        ET.SubElement(student_element, "status").text = student["Status"]

    tree = ET.ElementTree(root)
    ET.indent(tree, space="    ")  # pretty-print with indentation
    tree.write(XML_FILE, encoding="utf-8", xml_declaration=True)


def export_html(students, stats):
    """Load step: write a styled HTML table report of all students."""
    rows = ""
    for student in students:
        # Highlight students who meet the threshold.
        style = ' style="background-color:#e6f4ea;"' if student["Score"] >= SCORE_THRESHOLD else ""
        rows += (
            f"            <tr{style}>"
            f"<td>{student['ID']}</td>"
            f"<td>{html.escape(student['Name'])}</td>"
            f"<td>{html.escape(student['Branch'])}</td>"
            f"<td>{student['Score']}</td>"
            f"<td>{html.escape(student['Status'])}</td>"
            f"</tr>\n"
        )

    branch_text = ", ".join(
        f"{branch}: {count}"
        for branch, count in stats["count_per_branch"].items()
    )

    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Student Report - Aditya (RU-25-10088)</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #1a3a5c; }}
        table {{ border-collapse: collapse; width: 100%; }}
        th, td {{ border: 1px solid #999; padding: 8px; text-align: left; }}
        th {{ background-color: #1a3a5c; color: white; }}
        .summary {{ background-color: #eef3f8; padding: 15px; margin-bottom: 20px; }}
    </style>
</head>
<body>
    <h1>Student Report</h1>
    <div class="summary">
        <p><strong>Total records:</strong> {stats['total_records']}</p>
        <p><strong>Mean score:</strong> {stats['mean_score']}</p>
        <p><strong>Min score:</strong> {stats['min_score']} |
           <strong>Max score:</strong> {stats['max_score']}</p>
        <p><strong>Count per branch:</strong> {branch_text}</p>
        <p><strong>Students scoring {SCORE_THRESHOLD} or above:</strong>
           {len(stats['filtered'])} (highlighted in green)</p>
    </div>
    <table>
        <tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
{rows}    </table>
</body>
</html>
"""

    with open(HTML_FILE, "w", encoding="utf-8") as html_file:
        html_file.write(page)


def main():
    # --demo is accepted and does the same work as a normal run.
    if "--demo" in sys.argv:
        print("Demo mode: running the ETL pipeline.\n")

    # Extract
    create_csv()
    students = read_csv()
    print(f"CSV created and read: {CSV_FILE.name} ({len(students)} records)")

    # Transform
    stats = compute_statistics(students)
    print("\nSummary Statistics:")
    print(f"  Total records    : {stats['total_records']}")
    print(f"  Mean score       : {stats['mean_score']}")
    print(f"  Min score        : {stats['min_score']}")
    print(f"  Max score        : {stats['max_score']}")
    print("  Count per branch :")
    for branch, count in stats["count_per_branch"].items():
        print(f"    {branch}: {count}")

    print(f"\nStudents with score >= {SCORE_THRESHOLD} "
          f"({len(stats['filtered'])} students):")
    for student in stats["filtered"]:
        print(f"  {student['ID']}. {student['Name']} "
              f"({student['Branch']}) - {student['Score']}")

    # Load (export to all three formats)
    export_json(students, stats)
    export_xml(stats)
    export_html(students, stats)
    print("\nExported files:")
    print(f"  JSON : {JSON_FILE.name}")
    print(f"  XML  : {XML_FILE.name}")
    print(f"  HTML : {HTML_FILE.name}")


if __name__ == "__main__":
    main()
