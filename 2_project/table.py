import sqlite3
conn = sqlite3.connect("sqllite3.db")
conn.execute('''
        create table student(
             st_id INT PRIMARY KEY,
             st_Name VARCHAR (50),
             st_Roll_no VARCHAR(50),
             st_Department VARCHAR (50),
             st_Semester VARCHAR(50),
             st_Marks VARCHAR(40)
        )
    ''')

conn.commit()
conn.close()