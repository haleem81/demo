"""
utils/validation.py

Functions:
  - get_db_conn(conn_id): returns a DB connection (psycopg2 for Redshift; pyodbc for Sybase) or generic DB-API cursor
  - fetch_columns(conn, table, schema): returns ordered list of (col_name, data_type)
  - compare_schema(src_conn_id, tgt_conn_id, table, src_schema=None, tgt_schema=None)
  - compare_row_counts(src_conn_id, tgt_conn_id, table, src_schema=None, tgt_schema=None, threshold_pct=0.0)
  - compare_column_aggregates(src_conn_id, tgt_conn_id, table, columns, agg_funcs=['sum','count'], tolerance=0.001)
  - send_alert(subject, body): placeholder to send SNS/email
"""

import logging
import decimal
from airflow.hooks.base import BaseHook
import psycopg2
import pyodbc
import json
import boto3
from typing import List, Tuple

LOG = logging.getLogger(__name__)
LOG.setLevel(logging.INFO)


def get_redshift_conn(conn_id: str):
    """Return a psycopg2 connection for Redshift (Airflow connection must exist)."""
    conn = BaseHook.get_connection(conn_id)
    conn_str = {
        "host": conn.host,
        "port": conn.port or 5439,
        "dbname": conn.schema,
        "user": conn.login,
        "password": conn.password
    }
    return psycopg2.connect(
        host=conn_str["host"],
        port=conn_str["port"],
        dbname=conn_str["dbname"],
        user=conn_str["user"],
        password=conn_str["password"]
    )


def get_sybase_conn(conn_id: str):
    """Return a pyodbc connection for Sybase (ODBC DSN or connection string via Airflow Conn extras)."""
    conn = BaseHook.get_connection(conn_id)
    # Expect extras to contain 'driver' or ODBC connection string or DSN
    extras = conn.extra_dejson if conn.extra else {}
    if extras.get("odbc_conn_string"):
        conn_str = extras.get("odbc_conn_string")
        return pyodbc.connect(conn_str)
    # fallback to building a simple connection string (adjust driver as per environment)
    driver = extras.get("driver", "{Adaptive Server Enterprise}")
    conn_str = f"DRIVER={driver};SERVER={conn.host};PORT={conn.port};DATABASE={conn.schema};UID={conn.login};PWD={conn.password}"
    return pyodbc.connect(conn_str)


def fetch_columns_redshift(psyc_conn, table: str, schema: str = 'public') -> List[Tuple[str,str]]:
    cur = psyc_conn.cursor()
    cur.execute("""
        SELECT column_name, data_type
        FROM information_schema.columns
        WHERE table_schema = %s AND table_name = %s
        ORDER BY ordinal_position
    """, (schema, table))
    rows = cur.fetchall()
    cur.close()
    return [(r[0].lower(), r[1].lower()) for r in rows]


def fetch_columns_sybase(pyodbc_conn, table: str, schema: str = 'dbo') -> List[Tuple[str,str]]:
    cur = pyodbc_conn.cursor()
    # Sybase information schema might differ; adjust if necessary
    cur.execute("""
        SELECT c.name, t.name
        FROM syscolumns c
        JOIN systypes t ON c.usertype = t.usertype
        JOIN sysobjects o ON c.id = o.id
        WHERE o.name = ?
        ORDER BY c.colid
    """, (table,))
    rows = cur.fetchall()
    cur.close()
    return [(r[0].lower().strip(), str(r[1]).lower().strip()) for r in rows]


def compare_schema(src_conn_id: str, tgt_conn_id: str, table: str, src_schema: str = None, tgt_schema: str = 'public'):
    """
    Compare column lists between source (Sybase) and target (Redshift).
    Raises Exception if mismatch found.
    """
    LOG.info("Starting schema compare for %s", table)
    # get connections
    syb_conn = get_sybase_conn(src_conn_id)
    red_conn = get_redshift_conn(tgt_conn_id)
    try:
        src_cols = fetch_columns_sybase(syb_conn, table, src_schema)
        tgt_cols = fetch_columns_redshift(red_conn, table, tgt_schema)
        src_col_names = [c[0] for c in src_cols]
        tgt_col_names = [c[0] for c in tgt_cols]

        src_set = set(src_col_names)
        tgt_set = set(tgt_col_names)

        missing_in_tgt = src_set - tgt_set
        extra_in_tgt = tgt_set - src_set

        if missing_in_tgt or extra_in_tgt:
            msg = {
                "table": table,
                "missing_in_target": list(missing_in_tgt),
                "extra_in_target": list(extra_in_tgt),
                "src_columns": src_col_names,
                "tgt_columns": tgt_col_names
            }
            LOG.error("Schema mismatch: %s", json.dumps(msg))
            send_alert(f"Schema mismatch for {table}", json.dumps(msg, indent=2))
            raise ValueError(f"Schema mismatch for {table}. Missing: {missing_in_tgt}, Extra: {extra_in_tgt}")
        LOG.info("Schema matched for %s", table)
    finally:
        syb_conn.close()
        red_conn.close()


def compare_row_counts(src_conn_id: str, tgt_conn_id: str, table: str, src_schema: str = None, tgt_schema: str = 'public', threshold_pct: float = 0.0):
    """
    Compare row counts between source (Sybase) and target (Redshift).
    threshold_pct -> allowed difference percentage (e.g., 0.01 for 1%)
    """
    LOG.info("Starting row count compare for %s", table)
    syb_conn = get_sybase_conn(src_conn_id)
    red_conn = get_redshift_conn(tgt_conn_id)
    try:
        syb_cur = syb_conn.cursor()
        red_cur = red_conn.cursor()

        syb_q = f"SELECT COUNT(*) FROM {table}"
        red_q = f"SELECT COUNT(*) FROM {tgt_schema}.{table}"

        syb_cur.execute(syb_q)
        src_count = int(syb_cur.fetchone()[0])

        red_cur.execute(red_q)
        tgt_count = int(red_cur.fetchone()[0])

        LOG.info("Row counts: src=%s tgt=%s", src_count, tgt_count)

        if src_count == 0 and tgt_count == 0:
            LOG.info("Both counts zero; passing")
            return True

        if src_count == 0 and tgt_count != 0:
            send_alert(f"Row count mismatch for {table}", f"Source is zero but target {tgt_count}.")
            raise ValueError("Source zero, target non-zero")

        diff = abs(src_count - tgt_count)
        pct_diff = diff / max(src_count, 1)
        if pct_diff > threshold_pct:
            body = f"Row count diff for {table}: src={src_count}, tgt={tgt_count}, pct_diff={pct_diff:.4f}"
            LOG.error(body)
            send_alert(f"Row count mismatch for {table}", body)
            raise ValueError(body)
        LOG.info("Row count within threshold for %s (pct_diff=%s)", table, pct_diff)
        return True
    finally:
        syb_conn.close()
        red_conn.close()


def compare_column_aggregates(src_conn_id: str, tgt_conn_id: str, table: str, columns: List[str], src_schema: str = None, tgt_schema: str = 'public', agg_funcs: List[str] = ['sum'], tolerance: float = 0.001):
    """
    Compare aggregates (sum, avg, min, max) for selected numeric columns.
    Useful for deeper validation.
    """
    LOG.info("Starting aggregate compare for %s columns %s", table, columns)
    syb_conn = get_sybase_conn(src_conn_id)
    red_conn = get_redshift_conn(tgt_conn_id)
    try:
        scur = syb_conn.cursor()
        rcur = red_conn.cursor()

        mismatches = []
        for col in columns:
            # build query for the source and target
            src_q = f"SELECT SUM({col}), AVG({col}), MIN({col}), MAX({col}) FROM {table}"
            tgt_q = f"SELECT SUM({col}), AVG({col}), MIN({col}), MAX({col}) FROM {tgt_schema}.{table}"

            try:
                scur.execute(src_q)
                s_vals = scur.fetchone()
                rcur.execute(tgt_q)
                r_vals = rcur.fetchone()
            except Exception as e:
                LOG.exception("Aggregate query failed for %s.%s", table, col)
                mismatches.append((col, "query_failed", str(e)))
                continue

            # compare each aggregate allowing for numeric tolerances and rounding
            for idx, agg_name in enumerate(['sum', 'avg', 'min', 'max']):
                s_val = s_vals[idx] if s_vals else None
                r_val = r_vals[idx] if r_vals else None

                # normalize decimal.Decimal
                def norm(v):
                    if v is None:
                        return None
                    if isinstance(v, decimal.Decimal):
                        return float(v)
                    return float(v)

                try:
                    s_n = norm(s_val)
                    r_n = norm(r_val)
                except Exception:
                    s_n, r_n = s_val, r_val

                if s_n is None and r_n is None:
                    continue

                if s_n is None or r_n is None:
                    mismatches.append((col, agg_name, s_n, r_n))
                    continue

                # relative tolerance
                denom = abs(s_n) if abs(s_n) > 1e-9 else 1.0
                rel_diff = abs(s_n - r_n) / denom
                if rel_diff > tolerance:
                    mismatches.append((col, agg_name, s_n, r_n, rel_diff))

        if mismatches:
            body = f"Aggregate validation failed for {table}: {json.dumps(mismatches, default=str)}"
            LOG.error(body)
            send_alert(f"Aggregate mismatch for {table}", body)
            raise ValueError(body)
        LOG.info("Aggregate checks passed for %s", table)
        return True
    finally:
        syb_conn.close()
        red_conn.close()


def send_alert(subject: str, body: str):
    """
    Simple SNS publish or e-mail. Replace with your org's alerting mechanism.
    Credentials/ARN should be in env or Airflow Variables.
    """
    LOG.info("Sending alert: %s", subject)
    try:
        sns_arn = BaseHook.get_variable("validation_sns_arn")
    except Exception:
        sns_arn = None

    if sns_arn:
        sns = boto3.client('sns')
        sns.publish(TopicArn=sns_arn, Subject=subject, Message=body)
        LOG.info("Published alert to SNS")
    else:
        # fallback: log or send email via SES/SMTP - here we just log
        LOG.warning("No SNS ARN configured. Alert body:\n%s", body)
