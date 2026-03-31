import csv
import os
import logging
import psycopg2

# -------------------------
# Logging Setup
# -------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filename="invoices.log"
)

# -------------------------
# Extract
# -------------------------
def fetch_invoices():
    invoices = []
    try:
        with open("invoices.csv", mode="r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                invoices.append(row)
        logging.info(f"Fetched {len(invoices)} invoices from CSV")
        return invoices
    except FileNotFoundError:
        logging.error("File not found: invoices.csv")
        return []

# -------------------------
# Transform
# -------------------------
def validate_invoice(invoice):
    if invoice.get("amount_usd", 0) <= 0:
        return False
    if invoice.get("client", "").strip() == "":
        return False
    return True

def simplify_invoices(invoices):
    simplified_list = [] 
    for invoice in invoices:
        simplified = {   
            "client": invoice["client"].strip().title(),
            "amount_usd": float(invoice["amount"])
        }
        if validate_invoice(simplified):
            simplified_list.append(simplified)  
        else:
            logging.warning(f"Invalid invoice skipped: {invoice}")
    logging.info(f"{len(simplified_list)} valid invoices after transform")
    return simplified_list

# -------------------------
# Load
# -------------------------
def load_to_postgres(simplified_list):
    try:
        conn = psycopg2.connect(
            host=os.getenv("PG_HOST", "localhost"),
            port=os.getenv("PG_PORT", "5432"),
            dbname=os.getenv("PG_DBNAME", "postgres"),
            user=os.getenv("PG_USER", "postgres"),
            password=os.getenv("PGPASSWORD")
        )
        cur = conn.cursor()
        sql = """INSERT INTO invoices (client, amount_usd) 
                 VALUES (%s, %s) ON CONFLICT DO NOTHING;"""
        for item in simplified_list:
            cur.execute(sql, (item["client"], item["amount_usd"]))
        conn.commit()
        cur.close()
        conn.close()
        logging.info(f"{len(simplified_list)} invoices loaded to PostgreSQL")
    except psycopg2.Error as e:
        logging.error(f"Error loading to PostgreSQL: {e}")

# -------------------------
# Run ETL
# -------------------------
def run_etl():
    logging.info("ETL Pipeline started")
    invoices = fetch_invoices()
    simplified = simplify_invoices(invoices)
    if simplified:
        load_to_postgres(simplified)
        logging.info("ETL Pipeline completed successfully")
    else:
        logging.warning("No valid invoices to load")

if __name__ == "__main__":
    run_etl()
