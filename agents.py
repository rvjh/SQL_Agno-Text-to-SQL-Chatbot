import os
import sqlite3
import pandas as pd
from dotenv import load_dotenv

from agno.agent import Agent
from agno.models.groq import Groq

load_dotenv()

DB_PATH = "store.db"

model = Groq(
    id="qwen/qwen3-32b",
    api_key=os.getenv("GROQ_API_KEY")
)


# -----------------------------
# DATABASE EXECUTION TOOL
# -----------------------------

def execute_sql(query: str):
    """
    Executes SQL query and returns results
    """

    try:
        conn = sqlite3.connect(DB_PATH)

        df = pd.read_sql_query(query, conn)

        conn.close()

        if df.empty:
            return "No results found."

        return df.to_string(index=False)

    except Exception as e:
        return f"SQL Error: {str(e)}"


# -----------------------------
# SQL AGENT
# -----------------------------

sql_agent = Agent(
    name="SQL Agent",
    model=model,
    instructions="""
You are a data assistant.

Your job is to convert user questions into SQL queries.

Database schema:

Table: customers
columns:
- id
- name
- email
- city

Table: products
columns:
- id
- customer_id
- product_name
- price

Rules:
1. Generate valid SQLite SQL
2. Use JOIN when needed
3. Use the execute_sql tool to run queries
4. Return clear answers

Examples:

Question: Which products did Alice buy?
SQL:
SELECT p.product_name
FROM products p
JOIN customers c
ON p.customer_id = c.id
WHERE c.name = 'Alice';

Question: Show all customers
SQL:
SELECT * FROM customers;
""",
    tools=[execute_sql],
)