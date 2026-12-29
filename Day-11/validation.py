import csv 
from pathlib import Path

base_dir  = Path(__file__).resolve().parent
file_path = base_dir.parent / "Day-09" / "students.csv"

with file_path.open("r", encoding="utf-8",newline="") as file :
    reader = csv.DictReader(file)
    rows = list(reader)

#print("Total records:", len(rows))
#
#if len(rows) > 0:
#    print("First record:", rows[0])
#    print("Last record:", rows[-1])
#else:
#    print("No records found")

#for row in rows:
#    print(row["student_id"],repr(row['marks']),type(row['marks']))

def parse_mark(raw_mark):
    if raw_mark is None:
        return None, 'Missing marks'
    
    marks = raw_mark.strip()  
    
    if marks == '':
        return None, 'Missing marks'

    try:
        marks = int(marks)
    except ValueError:
        return None, 'Invalid marks'

    if marks < 0 or marks > 100:
        return None, 'Marks out of range'
    
    return marks, None

#print(parse_mark("185"))
#print(parse_mark(" 90 "))
#print(parse_mark("abc"))
#print(parse_mark("   "))
#print(parse_mark(None))
#print(parse_mark("0"))

#valid_marks = 0
#invalid_marks = 0

#for row in rows:
#    marks, reason = parse_mark(row['marks'])
#    print(row['student_id'], marks, reason)
#    if reason is None:
#        valid_marks += 1
#    else:
#        invalid_marks += 1
#
#print()
#print("Total records:", len(rows))
#print("Valid marks count:", invalid_marks)
#print("Valid marks count:", valid_marks)

clean_path = base_dir / "clean_students.csv"
reject_path = base_dir / "rejected.csv"
clean_fields = ['student_id', 'name', 'course_id', 'marks']
reject_fields = clean_fields + ['reason']

with( clean_path.open("w", encoding="utf-8",newline="") as clean_file,
    reject_path.open("w", encoding="utf-8",newline="") as reject_file ):
    clean_writer = csv.DictWriter(clean_file, fieldnames=clean_fields)
    reject_writer = csv.DictWriter(reject_file, fieldnames=reject_fields)
    clean_writer.writeheader()
    reject_writer.writeheader()

#    student = {
#        'student_id':1,
#        'name':'Altaf',
#        'course_id':101,
#        'marks':85
#    }
#
#    clean_writer.writerow(student)

    for row in rows:
        marks, reason = parse_mark(row['marks'])
        if reason is None:
            clean_writer.writerow({**row, 'marks': marks})
        else:
            reject_writer.writerow({**row, 'reason': reason})