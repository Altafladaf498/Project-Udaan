# Day 13 - JSON Basics and Defensive Parsing

## Objective
Read, extract and validate student records from JSON
files using Python.

## Concepts Covered
- JSON Objects and Arrays
- JSON to Python Data Type Conversion
- json.load() and json.loads()
- Nested Data Extraction
- Missing Field Handling
- Null Value Handling
- Dictionary get() Method
- JSONDecodeError Handling
- Data Validation and Exception Handling

## Mini Project
Student JSON Data Extractor and Validator

## Validation Rules
- Reject missing marks.
- Reject null marks.
- Reject non-integer marks.
- Accept marks between 0 and 100 inclusive.
- Preserve valid zero marks.

## Execution Results

| Metric | Count |
|--------|-------|
| Total Records | 10 |
| Valid Records | 5 |
| Rejected Records | 5 |

## Technologies Used
- Python
- JSON
- pathlib
- Git and GitHub

## Learning Outcome
Learned how to extract structured JSON data,
identify invalid records and separate valid
and rejected records for further processing.