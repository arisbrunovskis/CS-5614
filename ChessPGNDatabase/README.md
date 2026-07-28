# Chess PGN Database

## Project Description

The Chess PGN Database stores chess games imported in PGN format.
The database allows users to organize and search games by opponent,
opening, result, date, event, and time control.

## Files

- `01_create_database.sql` creates the database and tables.
- `02_insert_sample_data.sql` inserts sample records.
- `03_verification_queries.sql` verifies the tables and sample data.
- `ID.txt` contains student identification information.

## Database Tables

The database contains the following tables:

- Users
- Opponents
- Openings
- TimeControls
- Events
- Games

The Games table is the central table and contains foreign keys that
reference the other tables.

## Execution Order

Run the SQL files in this order:

1. `01_create_database.sql`
2. `02_insert_sample_data.sql`
3. `03_verification_queries.sql`

The project was designed for MySQL 8.0 or later.