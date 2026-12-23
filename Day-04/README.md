# Day 04 - SQL Revision and File Handling

## Topics revised

- DBMS, RDBMS and ORDBMS
- Primary key, unique key, foreign key and NULL
- DDL, DML and SELECT queries
- Difference between a PostgreSQL database and a SQL file
- Using PowerShell, VS Code and psql

## Practical work

I created a separate Udaan folder to avoid problems with the old directory path.

```powershell
New-Item -ItemType Directory -Force C:\Udaan
Set-Location C:\Udaan
```

I connected to the PostgreSQL database and checked its tables.

```sql
\c udaan_database
\dt
```

The database existed but contained no tables. I prepared separate files for the schema, records and queries instead of keeping all the commands in the SQL Shell history.

## File organisation

| File | Purpose |
| --- | --- |
| schema.sql | Table definitions and constraints |
| insert_data.sql | Sample data |
| practice.sql | SQL queries |

Saving a SQL file does not execute the commands. The file must be run through psql or another PostgreSQL client.

The new database schema and sample records were completed on [Day 05](../Day-05/).
