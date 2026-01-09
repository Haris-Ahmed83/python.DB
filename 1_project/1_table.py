import sqlite3
conn=sqlite3.connect("sqlite3.db")
conn.execute('''
        Create table student(
             st_ID INT PRIMARY KEY,
             st_name VARCHAR(50),
             st_class VARCHAR (30),
             st_email VARCHAR(40)
        )

    ''')

conn.commit()
conn.close()
