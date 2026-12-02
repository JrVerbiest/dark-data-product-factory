"""Load every CSV in data/raw into leuven.duckdb, one table per file, for the DuckDB extension in
VS Code (the database explorer and explore.sql). The agents don't use it: they read the CSV files."""
from pathlib import Path

import duckdb

root = Path(__file__).parent.parent
db = root / "leuven.duckdb"
db.unlink(missing_ok=True)
# The extension ships an older DuckDB than the one in .venv: write a file both can read.
con = duckdb.connect()
con.execute(f"ATTACH '{db}' AS leuven (STORAGE_VERSION 'v1.2.0')")
for csv in sorted((root / "data" / "raw").glob("*.csv")):
    con.execute(f"CREATE TABLE leuven.{csv.stem} AS SELECT * FROM read_csv('{csv}')")
print(f"{db.name}: {len(con.execute('SHOW TABLES FROM leuven').fetchall())} tables")
