"""
Name: Aditya
Roll Number: RU-25-10088
Unit: 4
Question Number: Q4.1
Title: Multi-File Log Analyzer & Report Generator
"""

import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

# All files are created next to this script, whatever the current folder is.
BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"

# Fixed sample data, so the output is the same on every run.
# Each line has: timestamp, severity level, and a message.
SAMPLE_LINES = [
    "2026-12-19 09:00:01 INFO Server started successfully",
    "2026-12-19 09:00:05 INFO User Aditya logged in",
    "2026-12-19 09:01:10 INFO Database connection established",
    "2026-12-19 09:02:22 WARNING High memory usage detected",
    "2026-12-19 09:03:15 INFO User Raunak logged in",
    "2026-12-19 09:04:40 ERROR Database query failed timeout",
    "2026-12-19 09:05:02 INFO File upload completed successfully",
    "2026-12-19 09:06:18 WARNING Slow response time detected",
    "2026-12-19 09:07:30 INFO User Akshat logged in",
    "2026-12-19 09:08:45 ERROR Failed to open configuration file",
    "2026-12-19 09:09:12 INFO Cache cleared successfully",
    "2026-12-19 09:10:05 INFO User Aditya downloaded report file",
    "2026-12-19 09:11:27 WARNING Disk space running low",
    "2026-12-19 09:12:33 INFO Backup completed successfully",
    "2026-12-19 09:13:50 ERROR User login failed wrong password",
    "2026-12-19 09:14:08 INFO Server health check passed",
    "2026-12-19 09:15:19 WARNING High CPU usage detected",
    "2026-12-19 09:16:44 INFO Database backup saved to file",
    "2026-12-19 09:17:29 ERROR Network connection failed timeout",
    "2026-12-19 09:18:55 INFO User Raunak logged out",
    "2026-12-19 09:19:36 INFO User Akshat downloaded report file",
    "2026-12-19 09:20:00 WARNING Memory usage still high",
    "2026-12-19 09:21:14 INFO Server shutdown completed successfully",
    "2026-12-19 09:22:00 INFO Server restarted successfully",
]


def create_sample_log():
    """Write the sample log file using mode 'w' (write)."""
    with open(LOG_FILE, "w", encoding="utf-8") as log:
        for line in SAMPLE_LINES:
            log.write(line + "\n")


def analyze_log():
    """Read the log file using mode 'r' and collect statistics."""
    with open(LOG_FILE, "r", encoding="utf-8") as log:
        content = log.read()

    lines = content.splitlines()
    words = content.split()

    # Count how many lines belong to each severity level.
    severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        for level in severity_counts:
            if f" {level} " in line:
                severity_counts[level] += 1

    # Find the 5 most frequent words. Words are made lowercase and
    # punctuation / numbers are removed, so only real words are counted.
    # The severity labels themselves are skipped, as they are counted above.
    severity_words = {"info", "warning", "error"}
    clean_words = [
        word
        for word in re.findall(r"[a-zA-Z]+", content.lower())
        if word not in severity_words
    ]
    top_words = Counter(clean_words).most_common(5)

    return {
        "total_lines": len(lines),
        "total_words": len(words),
        "total_characters": len(content),
        "severity_counts": severity_counts,
        "top_words": top_words,
    }


def write_report(stats):
    """Write the formatted report using mode 'w' and return its text."""
    lines = []
    lines.append("=" * 50)
    lines.append("        SERVER LOG ANALYSIS REPORT")
    lines.append("=" * 50)
    lines.append(f"Log file            : {LOG_FILE.name}")
    lines.append(f"Total lines         : {stats['total_lines']}")
    lines.append(f"Total words         : {stats['total_words']}")
    lines.append(f"Total characters    : {stats['total_characters']}")
    lines.append("")
    lines.append("Severity Level Counts:")
    for level, count in stats["severity_counts"].items():
        lines.append(f"  {level:<10}: {count}")
    lines.append("")
    lines.append("Top 5 Most Frequent Words:")
    for rank, (word, count) in enumerate(stats["top_words"], start=1):
        lines.append(f"  {rank}. {word} - {count} times")
    lines.append("=" * 50)

    report_text = "\n".join(lines) + "\n"

    with open(REPORT_FILE, "w", encoding="utf-8") as report:
        report.write(report_text)

    return report_text


def append_audit_log(stats):
    """Append one execution entry using mode 'a' (append)."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"[{timestamp}] Log analyzer executed | "
        f"lines={stats['total_lines']} "
        f"INFO={stats['severity_counts']['INFO']} "
        f"WARNING={stats['severity_counts']['WARNING']} "
        f"ERROR={stats['severity_counts']['ERROR']} | "
        f"report written to {REPORT_FILE.name}\n"
    )
    with open(AUDIT_FILE, "a", encoding="utf-8") as audit:
        audit.write(entry)
    return entry.strip()


def main():
    # --demo is accepted and does the same work as a normal run.
    if "--demo" in sys.argv:
        print("Demo mode: running the log analyzer.\n")

    create_sample_log()
    print(f"Sample log created: {LOG_FILE.name} ({len(SAMPLE_LINES)} lines)")

    stats = analyze_log()
    report_text = write_report(stats)
    print(report_text, end="")

    audit_entry = append_audit_log(stats)
    print(f"Audit entry appended to {AUDIT_FILE.name}:")
    print(audit_entry)


if __name__ == "__main__":
    main()
