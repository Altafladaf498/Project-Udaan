# Day 09 - Student CSV Reader

A small Python project for reading and inspecting raw CSV records.

## Topics

- File handling and pathlib
- csv.reader and csv.DictReader
- Header handling and record counting
- Inspecting missing and non-numeric values
- Handling a missing file

## Files

- students.csv - 10 fictional student records, including a quoted comma, blank marks and non-numeric marks.
- read_csv.py - Student CSV Reader (final practice reference).
- practice.py - Combined examples from the Day 09 file-handling and CSV lesson.

## Run

From the Project-Udaan folder:

    python Day-09/read_csv.py

## Sample Output

- Total records: 10
- Missing marks: 1
- Suspicious marks: 1

The script reads the original CSV without changing it. This is raw data inspection, not full data cleaning or validation.
