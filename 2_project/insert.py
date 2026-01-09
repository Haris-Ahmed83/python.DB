import sqlite3
conn=sqlite3.connect("sqllite3.db")
conn.execute('''
    insert into student(st_id,"st_Name",st_Roll_no,"st_Department","st_Semester","st_marks") VALUES 
             (02,"Ali",202546,"Com","3rd","20"),
             (03,"Ahmed",202527,"English","3rd","30"),
             (04,"Moiz",202428,"Math","3rd","89"),
             (05,"Sara",202429,"Computer science","3rd","94"),
             (06,"Zain",202435,"Software","3rd","29"),
             (07,"Nabeel",202445,"Computer Science","3rd","93"),
             (08,"Noor",202465,"Software","3rd","91"),
             (09,"Zara",202495,"Math","3rd","19"),
             (10,"Saad",208425,"English","3rd","59")
            

    ''')
conn.commit()
conn.close()