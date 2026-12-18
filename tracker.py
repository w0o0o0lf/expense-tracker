import sqlite3
from datetime import date
conn= sqlite3.connect("expenses.db")
cur=conn.cursor()
cur.execute("""
   CREATE TABLE IF NOT EXISTS expenses (id integer primary key,title text ,amount real,category text,date text)
""")
tite=input("enter title:")
amount=float(input("enter amount:"))
category=input("enter category:")
cur.execute("""
    insert into expenses (title,amount,category,date) values (?,?,?,?)""",(tite,amount,category,date.today().isoformat())
            )
cur.execute("select *from expenses")
rows = cur.fetchall()
for row in rows:
    print (row)
    print("group category")
    cur.execute("select category ,sum(amount) from expenses group by category")
    for category in cur.fetchall():
        print(category,total)
conn.commit()
conn.close()

