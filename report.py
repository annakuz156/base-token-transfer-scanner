import sqlite3
import pandas as pd

conn = sqlite3.connect("transfers.db")
df = pd.read_sql_query("SELECT * FROM transfers", conn)

if len(df) == 0:
    print("empty")
    exit()

print("total:", len(df))
print("unique tokens:", df["token"].nunique())
print("top tokens:")
print(df["token"].value_counts().head(10))
print("top senders:")
print(df["sender"].value_counts().head(10))
print("top receivers:")
print(df["receiver"].value_counts().head(10))
