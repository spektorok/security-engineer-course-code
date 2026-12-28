"""Can the name of a column travel as a value? Try it on a tiny table."""
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE invoices (id, sum)")
db.executemany("INSERT INTO invoices VALUES (?, ?)", [(1001, 120), (1002, 9400)])
print("ORDER BY ? DESC  ", db.execute("SELECT id, sum FROM invoices ORDER BY ? DESC", ("sum",)).fetchall())
print("ORDER BY sum DESC", db.execute("SELECT id, sum FROM invoices ORDER BY sum DESC").fetchall())
