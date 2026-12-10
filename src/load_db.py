
from pathlib import Path
import pandas as pd
import sqlite3

ROOT = Path(__file__).resolve().parents[1]
CLEAN = ROOT / "data" / "clean"
DB = ROOT / "data" / "survey.db"
SCHEMA = ROOT / "sql" / "schema.sql"


def create_tables(conn) -> None:
    """Runs the schema"""
    sql_text = SCHEMA.read_text()
    conn.executescript(sql_text)


def load_csv(conn, table, path) -> None:
    """Inserts the rows"""
    df = pd.read_csv(path)
    df.to_sql(table, conn, if_exists="append", index=False)
    print(f"{table}: loaded {len(df):,} rows")


def main() -> None:
    """Runs the functions"""
    conn = sqlite3.connect(DB)
    conn.execute("PRAGMA foreign_keys = ON")
    create_tables(conn)
    load_csv(conn, "questions", CLEAN / "questions.csv")
    load_csv(conn, "schools", CLEAN / "schools.csv")
    load_csv(conn, "responses", CLEAN / "responses.csv")
    conn.commit()
    for table in ["questions", "schools", "responses"]:
        n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table}: {n:,} rows")
    conn.close()

if __name__ == "__main__":
    main()
