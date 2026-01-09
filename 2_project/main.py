from tabulate import tabulate
import sqlite3
conn = sqlite3.connect("sqllite3.db")
cursors=conn.cursor()

print("===Wellcome to Student portal===")
while True:
    print("1.show All Data")
    print("2.Add New student")
    print("3.Delete student")
    print("4.Update Marks")
    print("0.Exit")
    
    choose= int(input("Enter Your Choice"))
    if choose==1:
        print("/nFetching all student record...")
        cursors.execute("select  * from student")
        result= cursors.fetchall()
        for data in result:
            print(f{data[0]})
        
        print("=====================================================")
    elif choose==2:
        st_id=int(input("Enter a your id"))
        st_name= input("Enter your Name now")
        st_Roll_no= int(input("Enter your Rollno now"))
        st_Department= input("Enter your Department now")
        st_Semester= int(input("Enter your Semester now"))
        st_Marks = int(input("Enter your Marks"))

        cursors.execute("insert into student(st_id,st_Name,st_Roll_no,st_Department,st_Semester,st_Marks)VALUES(?,?,?,?,?,?)",( st_id,st_name,st_Roll_no,st_Department,st_Semester,st_Marks))
        conn.commit()
        print("===Adding sucessfully===")
        print("=====================================================")
    

    elif choose==3:
        print("Enter iD that you want to delete")
        delete_Id=int(input("Enter your Student Id"))
        cursors.execute("""Delete from student WHERE st_id=?""",(delete_Id,))
        if cursors.rowcount <0:
            print("invilid roll_no")
        else:
            print(f"===ID:- {delete_Id} Deleted.updated student list===")
        conn.commit()
        print("=====================================================")
    elif choose==4:
        target_id=int(input("Enter your ID"))
        new_marks=int(input("Enter your updated marks"))
        cursors.execute("""UPDATE student set st_Marks=? WHERE st_id=?""",(new_marks,target_id))
        conn.commit()
        print("===SUCESSFULLY UPDATED")
        1
    
    elif choose==0:
        conn.commit()
        conn.close()
        print("=============Bye==============")
        break

        
        
    

