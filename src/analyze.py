# analyze.py
from pathlib import Path
import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "data" / "survey.db"
QUERIES = ROOT / "sql" / "queries"
OUTPUT = ROOT / "output"

def run_query(conn, name) -> pd.DataFrame: 
    sql = (QUERIES / f"{name}.sql").read_text()
    return pd.read_sql(sql, conn)

def main() -> None:
    conn = sqlite3.connect(DB)
    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = {
        "school_gaps": pd.read_sql("SELECT * FROM school_gaps_v", conn),
        "gaps_by_question": run_query(conn, "gaps_by_question"),
        "gaps_by_size": run_query(conn, "gaps_by_size")
    }
    for name, df in results.items():
        df.to_csv(OUTPUT / f"{name}.csv", index=False)
    print(results["gaps_by_question"].to_string(index=False))
    conn.close()

if __name__ == "__main__":
    main()
