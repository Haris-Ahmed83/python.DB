import sqlite3
conn=sqlite3.connect("sqlite.db")
ins='''
    insert into student(st_ID,st_name,st_class,st_email) VALUES (7,"Moiz","8th","moix9887@gmail.com")
    


    '''
conn.execute(ins)
conn.commit()
conn.close()
