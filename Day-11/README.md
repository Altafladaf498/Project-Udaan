# Day 11 - CSV Validation and PostgreSQL

Today I practiced validating CSV data using Python and importing
and exporting CSV files using PostgreSQL.

## What I Learned

- Reading CSV files using DictReader.
- Writing CSV files using DictWriter.
- Validating marks and separating invalid records.
- Creating temporary tables in PostgreSQL.
- Importing and exporting CSV files using \copy.
- Sorting records using ORDER BY and LIMIT.
- Comparing CSV files using Python.
- Detecting duplicate student IDs using sets.

## Practice Results

### CSV Validation

- Total records: 10
- Valid records: 8
- Rejected records: 2

### PostgreSQL Import and Export

- Imported 12 raw records into a temporary table.
- Sorted records by student ID and marks.
- Exported the first 3 sorted records.

### File Reconciliation

| Check | Result |
|-------|--------|
| Header Match | True |
| Row Count Match | True |
| Data Match | False |

The data was different because Python exported the first three
original records, while PostgreSQL exported the first three
sorted records.

## Key Takeaway

Matching row counts does not guarantee matching data.
Checking actual values and duplicate records is also important.

## Tools Used

- Python
- PostgreSQL
- SQL Shell (psql)
- VS Code