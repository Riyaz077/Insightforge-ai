import re
import sqlite3
import pandas as pd
from app.core.config import MAX_SQL_ROWS

BLOCKED = re.compile(r"\b(drop|delete|insert|update|alter|create|replace|attach|detach|pragma)\b", re.I)

def dataframe_to_sql(df, table="business_data"):
    connection = sqlite3.connect(":memory:")
    df.to_sql(table, connection, index=False, if_exists="replace")
    return connection

def validate_sql(sql):
    clean = sql.strip().rstrip(";")
    if not clean.lower().startswith(("select", "with")):
        return False, "Only read-only SELECT or WITH queries are allowed."
    if BLOCKED.search(clean):
        return False, "Data-modification or schema-changing statements are blocked."
    return True, clean

def execute_sql(connection, sql):
    valid, clean = validate_sql(sql)
    if not valid:
        return None, clean
    try:
        result = pd.read_sql_query(clean, connection)
        return result.head(MAX_SQL_ROWS), f"Query executed successfully. Returned {len(result):,} rows."
    except Exception as exc:
        return None, f"SQL error: {exc}"

def generate_sql(question, columns, table="business_data"):
    question = question.lower()
    matches = [
        column for column in columns
        if any(part in question for part in column.lower().replace("_", " ").split())
    ]
    target = matches[-1] if matches else (columns[-1] if columns else "*")
    if any(word in question for word in ["top", "highest", "best", "largest"]):
        return f"SELECT * FROM {table} ORDER BY {target} DESC LIMIT 20;"
    if any(word in question for word in ["lowest", "worst", "smallest"]):
        return f"SELECT * FROM {table} ORDER BY {target} ASC LIMIT 20;"
    if any(word in question for word in ["average", "avg", "mean"]):
        return f"SELECT AVG({target}) AS average_value FROM {table};"
    if any(word in question for word in ["total", "sum", "revenue", "sales"]):
        return f"SELECT SUM({target}) AS total_value FROM {table};"
    if any(word in question for word in ["count", "how many", "number"]):
        return f"SELECT COUNT(*) AS record_count FROM {table};"
    return f"SELECT * FROM {table} LIMIT 50;"

def explain_sql(sql):
    return "Executes a read-only query against the active in-memory dataset."
