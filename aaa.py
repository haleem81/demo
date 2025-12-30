import sqlite3

# Create two in-memory databases
src_conn = sqlite3.connect(':memory:')   # source DB
tgt_conn = sqlite3.connect(':memory:')   # target DB

# Create tables
src_conn.execute("CREATE TABLE employees (id INTEGER, name TEXT, salary REAL)")
tgt_conn.execute("CREATE TABLE employees (id INTEGER, name TEXT, salary REAL)")

# Insert some data
src_conn.executemany("INSERT INTO employees VALUES (?, ?, ?)", [
    (1, 'Alice', 1000),
    (2, 'Bob', 1500),
    (3, 'Charlie', 2000)
])
tgt_conn.executemany("INSERT INTO employees VALUES (?, ?, ?)", [
    (1, 'Alice', 1000),
    (2, 'Bob', 1500),
    (3, 'Charlie', 2100)   # difference in salary to test aggregate mismatch
])

src_conn.commit()
tgt_conn.commit()

def fetch_columns(conn, table):
    cur = conn.cursor()
    cur.execute(f"PRAGMA table_info({table})")  # SQLite equivalent of information_schema
    cols = [row[1] for row in cur.fetchall()]   # column names
    cur.close()
    return cols

def compare_schema(src_conn, tgt_conn, table):
    src_cols = fetch_columns(src_conn, table)
    tgt_cols = fetch_columns(tgt_conn, table)
    missing_in_tgt = set(src_cols) - set(tgt_cols)
    extra_in_tgt = set(tgt_cols) - set(src_cols)
    if missing_in_tgt or extra_in_tgt:
        print(f"❌ Schema mismatch!\nMissing in target: {missing_in_tgt}\nExtra in target: {extra_in_tgt}")
    else:
        print(f"✅ Schema matches for table {table}")

compare_schema(src_conn, tgt_conn, 'employees')

tgt_conn.execute("ALTER TABLE employees ADD COLUMN department TEXT")
compare_schema(src_conn, tgt_conn, 'employees')


def compare_row_counts(src_conn, tgt_conn, table, threshold_pct=0.0):
    src_cur = src_conn.cursor()
    tgt_cur = tgt_conn.cursor()
    src_cur.execute(f"SELECT COUNT(*) FROM {table}")
    tgt_cur.execute(f"SELECT COUNT(*) FROM {table}")
    src_count = src_cur.fetchone()[0]
    tgt_count = tgt_cur.fetchone()[0]

    diff = abs(src_count - tgt_count)
    pct_diff = diff / max(src_count, 1)

    if pct_diff > threshold_pct:
        print(f"❌ Row count mismatch! src={src_count}, tgt={tgt_count}, pct_diff={pct_diff:.2%}")
    else:
        print(f"✅ Row counts match (src={src_count}, tgt={tgt_count})")


compare_row_counts(src_conn, tgt_conn, 'employees')


def compare_aggregates(src_conn, tgt_conn, table, column, tolerance=0.001):
    src_cur = src_conn.cursor()
    tgt_cur = tgt_conn.cursor()

    src_cur.execute(f"SELECT SUM({column}), AVG({column}), MIN({column}), MAX({column}) FROM {table}")
    tgt_cur.execute(f"SELECT SUM({column}), AVG({column}), MIN({column}), MAX({column}) FROM {table}")

    src_vals = src_cur.fetchone()
    tgt_vals = tgt_cur.fetchone()
    agg_names = ['sum', 'avg', 'min', 'max']

    for i, agg in enumerate(agg_names):
        s, t = src_vals[i], tgt_vals[i]
        diff = abs(s - t) / max(abs(s), 1)
        if diff > tolerance:
            print(f"❌ {agg.upper()} mismatch for {column}: src={s}, tgt={t}, diff={diff:.2%}")
        else:
            print(f"✅ {agg.upper()} match for {column}")


compare_aggregates(src_conn, tgt_conn, 'employees', 'salary')
