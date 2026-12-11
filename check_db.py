import sqlite3

for f in ["Dakar_auto.db", "Gaaraas.db"]:
    conn = sqlite3.connect(f)
    tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
    print(f, tables)
    for (t,) in tables:
        cols = [c[1] for c in conn.execute(f"PRAGMA table_info({t})").fetchall()]
        n = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
        print("  ", t, n, "rows", cols)
    conn.close()
