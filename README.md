## SQL_Agno – Text-to-SQL Chatbot

A minimal **Text-to-SQL chatbot** built with **Agno Agents**, **Groq**, **SQLite**, and **Gradio**.  
Ask natural-language questions about a small customer/products database and the agent will:

- **Understand your question**
- **Generate a valid SQLite query**
- **Execute it against `store.db`**
- **Return a readable answer**

---

## Features

- **Natural language to SQL**: Converts English questions into SQLite queries.
- **Tool-using agent**: Uses an `execute_sql` tool to safely run queries.
- **SQLite demo database**: `customers` and `products` tables with sample data.
- **Gradio UI**: Simple chat interface in the browser.
- **Config via `.env`**: Uses `GROQ_API_KEY` for the Groq LLM.

---

## Project Structure

```text
SQL_Agno/
├── app.py          # Gradio chat UI
├── agents.py       # Text-to-SQL agent and tools
├── db_setup.py     # SQLite database + seed data
├── store.db        # SQLite database file (created by db_setup.py)
├── requirements.txt
├── .env            # Environment variables (not for commit)
└── main.py         # Simple CLI entry (optional)
```

---

## How It Works

- **`agents.py`**
  - Loads environment variables with `python-dotenv`.
  - Creates a `Groq` model (default: `qwen/qwen3-32b`).
  - Defines an `execute_sql(query: str)` tool that:
    - Connects to `store.db`
    - Runs the SQL query with `pandas.read_sql_query`
    - Returns a formatted string or an error message.
  - Builds an `Agent` (`sql_agent`) with:
    - Clear instructions about the database schema:
      - `customers(id, name, email, city)`
      - `products(id, customer_id, product_name, price)`
    - Rules to always generate **valid SQLite**, join tables when needed, and use the `execute_sql` tool.

- **`app.py`**
  - Wraps `sql_agent.run(message)` in a `chat` function.
  - Exposes it via `gr.ChatInterface`, so you can chat in the browser.

- **`db_setup.py`**
  - Creates `customers` and `products` tables.
  - Seeds them with a few example rows (Alice, Bob, Charlie and their purchases).

---

## Prerequisites

- **Python** 3.10+ recommended
- A **Groq API key**
  - Get one from the Groq dashboard and keep it secret.

---

## Setup

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd SQL_Agno
```

### 2. Create and activate a virtual environment (recommended)

On Windows (PowerShell):

```bash
python -m venv .venv
.venv\Scripts\activate
```

On macOS/Linux:

```bash
python -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root (if it doesn’t exist) with at least:

```bash
GROQ_API_KEY=your_groq_api_key_here
```

> **Important**: Do **not** commit your real API keys.  
> The sample `.env` in this repo should be treated as an example only.

If you want to change the model, update `id` in `agents.py`:

```python
model = Groq(
    id="qwen/qwen3-32b",
    api_key=os.getenv("GROQ_API_KEY"),
)
```

### 5. Initialize the SQLite database

Run the setup script once to create and seed `store.db`:

```bash
python db_setup.py
```

You should see `Database created successfully!` and a `store.db` file in the project.

---

## Running the Chatbot

Start the Gradio app:

```bash
python app.py
```

Gradio will print a **local URL** (e.g. `http://127.0.0.1:7860`).  
Open it in your browser to start chatting with the Text-to-SQL agent.



## Example Questions

Try prompts like:

- **“Show all customers.”**
- **“Which products did Alice buy?”**
- **“List all products with their prices.”**
- **“Which customers bought an iPhone?”**
- **“Show all customers in London.”**

The agent will:

- Generate a SQL query matching your question
- Run it against the `customers` and `products` tables
- Return the results in an easy-to-read text format

---

## Customization Ideas

- **Extend the schema**: Add more tables/columns (orders, invoices, support tickets, etc.).
- **Plug into a real database**: Point `DB_PATH` to another SQLite file or adapt `execute_sql` for MySQL/PostgreSQL.
- **Improve prompts**: Add more examples and rules in the agent instructions.
- **Add auth/roles**: Restrict which queries a user can run.

---

## Troubleshooting

- **No results found**  
  The SQL query executed successfully but matched no rows. Check your filters (e.g. exact names like `"Alice"`).

- **SQL Error: ...**  
  The LLM generated invalid SQL or used a column/table that doesn’t exist. Refine your question or improve the agent instructions in `agents.py`.

- **Groq auth errors**  
  Ensure `GROQ_API_KEY` is set correctly in `.env` and that your key is active.

---


