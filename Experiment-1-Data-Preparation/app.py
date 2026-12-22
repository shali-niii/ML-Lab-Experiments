
import csv
import io
import json
import os
import sqlite3

from flask import Flask, request, redirect, render_template_string, Response

app = Flask(__name__)

DB = "placement.db"
SOURCE = "Placement_Data_Full_Class.csv"

FIELDS = [
    "gender", "ssc_p", "ssc_b", "hsc_p", "hsc_b",
    "hsc_s", "degree_p", "degree_t", "workex",
    "etest_p", "specialisation", "mba_p", "status", "salary"
]

COLUMNS = ["sl_no"] + FIELDS

OPTIONS = {
    "gender": ["M", "F"],
    "ssc_b": ["Central", "Others"],
    "hsc_b": ["Central", "Others"],
    "hsc_s": ["Commerce", "Science", "Arts"],
    "degree_t": ["Sci&Tech", "Comm&Mgmt", "Others"],
    "workex": ["Yes", "No"],
    "specialisation": ["Mkt&HR", "Mkt&Fin"],
    "status": ["Placed", "Not Placed"]
}


def column_sql(f):
    if f in OPTIONS:
        allowed = ",".join(f"'{v}'" for v in OPTIONS[f])
        return f"{f} TEXT NOT NULL CHECK ({f} IN ({allowed}))"

    if f == "salary":
        return "salary REAL CHECK (salary IS NULL OR salary > 0)"

    return f"{f} REAL NOT NULL CHECK ({f} BETWEEN 0 AND 100)"


def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    return con


def insert(con, columns, values):
    marks = ",".join("?" * len(columns))
    con.execute(
        f"INSERT INTO students ({','.join(columns)}) VALUES ({marks})",
        values
    )


def setup():
    con = connect()

    with con:
        con.execute(
            "CREATE TABLE IF NOT EXISTS students "
            "(sl_no INTEGER PRIMARY KEY AUTOINCREMENT, "
            + ", ".join(column_sql(f) for f in FIELDS)
            + ", CHECK ((status = 'Placed') = (salary IS NOT NULL)))"
        )

        empty = con.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0] == 0

        if empty and os.path.exists(SOURCE):
            with open(SOURCE, newline="", encoding="utf-8-sig") as f:
                for row in csv.DictReader(f):
                    insert(
                        con,
                        COLUMNS,
                        [row[c] or None for c in COLUMNS]
                    )

    con.close()


def all_rows():
    con = connect()

    rows = [
        dict(r)
        for r in con.execute("SELECT * FROM students ORDER BY sl_no DESC")
    ]

    con.close()
    return rows


PAGE = """<!doctype html>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Campus Placement Data</title>

<style>
body{font-family:sans-serif;margin:16px}
label,button{display:block;max-width:400px;margin:6px 0}
input,select,button{width:100%;padding:8px;box-sizing:border-box}
table{border-collapse:collapse}
td,th{border:1px solid #999;padding:4px}
</style>

<h2>Campus Placement Data ({{ rows|length }} records)</h2>

<p style="color:red">{{ error }}</p>

<form method="post">
{% for f in fields %}
<label>{{ f }}

{% if f in options %}
<select name="{{ f }}">
{% for o in options[f] %}
<option>{{ o }}</option>
{% endfor %}
</select>

{% else %}
<input name="{{ f }}" type="number" step="any" min="0"
{% if f != 'salary' %}max="100" required{% endif %}>
{% endif %}

</label>
{% endfor %}

<button>Save</button>
</form>

<p>
<a href="/export/csv">Download CSV</a> |
<a href="/export/json">Download JSON</a>
</p>

<div style="overflow-x:auto">
<table>
<tr>
{% for c in columns %}
<th>{{ c }}</th>
{% endfor %}
</tr>

{% for r in rows %}
<tr>
{% for c in columns %}
<td>{{ '' if r[c] is none else r[c] }}</td>
{% endfor %}
</tr>
{% endfor %}
</table>
</div>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    error = ""

    if request.method == "POST":
        values = [
            request.form.get(f, "").strip() or None
            for f in FIELDS
        ]

        con = connect()

        try:
            with con:
                insert(con, FIELDS, values)

            return redirect("/")

        except sqlite3.IntegrityError as e:
            error = f"Not saved: {e}"

        finally:
            con.close()

    return render_template_string(
        PAGE,
        rows=all_rows(),
        fields=FIELDS,
        columns=COLUMNS,
        options=OPTIONS,
        error=error
    )


@app.route("/export/<fmt>")
def export(fmt):
    rows = all_rows()

    if fmt == "json":
        body = json.dumps(rows, indent=2)
        mime = "application/json"

    elif fmt == "csv":
        out = io.StringIO()
        writer = csv.DictWriter(out, fieldnames=COLUMNS)
        writer.writeheader()
        writer.writerows(rows)

        body = out.getvalue()
        mime = "text/csv"

    else:
        return "Unknown format", 404

    return Response(
        body,
        mimetype=mime,
        headers={
            "Content-Disposition": f"attachment; filename=placement.{fmt}"
        }
    )


if __name__ == "__main__":
    setup()
    app.run(host="0.0.0.0", port=5001)
