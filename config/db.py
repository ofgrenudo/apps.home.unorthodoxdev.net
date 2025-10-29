import os
from dotenv import load_dotenv

load_dotenv()

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_PORT = os.getenv("DB_PORT")
DSN = f"postgresql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# TODO: need to do some import magic here that will connect to the database,
# and create the tables below...

SQL_CREATE_INVOICE_TABLE = """
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE TABLE apps.invoice ( 
    date_issued date NOT NULL, 
    due_date date NOT NULL, 
    payee varchar NOT NULL, 
    payer varchar NOT NULL, 
    id uuid DEFAULT uuid_generate_v4() NOT NULL, 
    file bytea NULL, 
    CONSTRAINT invoice_pk PRIMARY KEY (id)
);
"""

SQL_CREATE_INVOICE_ITEMS_TABLE = """
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE TABLE apps.invoice_items (
	id uuid DEFAULT uuid_generate_v4() NOT NULL,
	description varchar NULL,
	"cost" money NULL,
	CONSTRAINT invoice_items_pk PRIMARY KEY (id),
	CONSTRAINT invoice_items_invoice_fk FOREIGN KEY (id) REFERENCES apps.invoice(id)
);
"""
