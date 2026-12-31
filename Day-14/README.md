# Day 14 - Foundation Checkpoint

**Date:** 31 December 2026

## Objective

Review the Python, SQL, PostgreSQL and Git foundations practiced over the previous 13 days.

## Practice topics

- CSV filtering by course ID using Python.
- Marks validation and separation of valid and rejected records.
- SQL course-wise student counts, including empty courses.
- Transaction rollback and data safety.
- Git staging and checking staged changes.
- Reviewing previous exercises.

## CSV filtering

The script reads a fictional eight-record CSV with csv.DictReader(), filters course ID 101 and counts the matching students.

Run from this folder:

    python csv_filter.py

Expected output:

    Total rows: 8
    Altaf 85
    Rahul 78
    Arjun 100
    Om 65
    Filtered students: 4

## Key takeaways

- CSV field values are strings by default. Compare the course ID with "101", not 101.
- Initialize the counter before the loop so it does not reset on each iteration.
- Use pathlib to locate the input relative to the script.

The CSV filtering exercise was reviewed after correction. The remaining assessment exercises were reported complete; their final source files and results are not included here.
