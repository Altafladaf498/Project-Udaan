# Day 06 - SQL Transactions and Data Safety

## Topics

- BEGIN, COMMIT and ROLLBACK
- RETURNING and transaction isolation
- SAVEPOINT and partial rollback
- Failed transaction recovery
- Multiple savepoints
- Safe updates using constraints

## Practice

I used the students table from Day 05. I checked how a committed change becomes visible in another session and how to recover from an error using a savepoint.

In the partial rollback example, updating age to 20 and marks to 100, then rolling back to the first savepoint, restored marks to 85 while keeping age 20. Rolling back to an earlier savepoint also removes the savepoints created after it.

For safe updates, marks between 90 and 97 can be increased by 3 without exceeding 100. A value of 98 would violate the CHECK constraint after adding 3.

## Files

- `transactions.sql` - Transaction and savepoint examples, including manual isolation and error recovery steps.
- `practice.sql` - Safe update and RELEASE SAVEPOINT practice.

## Running the files

Use a separate PostgreSQL practice database with the schema and sample records in [Day 05](../Day-05/). Run `transactions.sql` and `practice.sql` with psql. The executable examples use ROLLBACK to leave the data unchanged. The commented COMMIT and error recovery exercises are for manual practice.

Safe update and RELEASE SAVEPOINT exercises were reviewed in Day 06; practical verification and the remaining independent questions are next.
