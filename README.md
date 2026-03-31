# Invoices ETL Pipeline 

**Automated ETL: CSV Invoices → PostgreSQL**

## Tech Stack:
Python | csv | psycopg2 | PostgreSQL | Logging

## Pipeline Steps:
- **Extract:** Read invoices from CSV file
- **Transform:** Validate + clean client names + amounts
- **Load:** Insert to PostgreSQL (skip duplicates)

## Features:
- ✅ Invalid invoice detection (amount = 0)
- ✅ Full error handling
- ✅ Automated logging to invoices.log
- ✅ Secure password via ENV variable

## Sample Log Output:
2026-03-30 03:27:53,412 - INFO - ETL Pipeline started
2026-03-30 03:27:53,425 - INFO - Fetched 4 invoices from CSV
2026-03-30 03:27:53,425 - WARNING - Invalid invoice skipped: {'id': '3', 'client': 'Max', 'amount': '0', 'currency': 'USD'}
2026-03-30 03:27:53,425 - INFO - 3 valid invoices after transform
2026-03-30 03:27:53,781 - INFO - 3 invoices loaded to PostgreSQL
2026-03-30 03:27:53,781 - INFO - ETL Pipeline completed successfully

## Run:
pip install psycopg2-binary
python etl_pipeline.py

## Sample Log Output:
INFO - Fetched 4 invoices from CSV
WARNING - Invalid invoice skipped (amount=0)
INFO - 3 invoices loaded to PostgreSQL

Portfolio by Oussama | Data Engineer


