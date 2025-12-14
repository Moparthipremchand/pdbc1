import mysql.connector
pdbc_connection=mysql.connector.connect (
    host="localhost",
    user="root",
    database="student_management_system_pdbc",
    password="Premchand@123"
)
# print(pdbcconnection)

cursorobj=pdbc_connection.cursor()


def s_add():
    s_id=input("enter stuent id  :")
    s_name=input("enter stuent name :").strip().lower()
    s_age=int(input(" enter student age  :"))
    s_year=int(input("enter student year  :"))
    s_branch=input("enter student branch  :").strip().lower()
    
    insert_query="insert into student_management (s_id, s_name, s_age, s_year, s_branch) values (%s,%s,%s,%s,%s)"
    cursorobj.execute(insert_query,(s_id, s_name, s_age,s_year,s_branch))
    pdbc_connection.commit()
    print("stuent details added successfully  ")
def s_get():
    student_id=input("enter student id  :")
    # student_name=input("enter student name  :")
    get_details="select * from student_management where s_id=%s "
    cursorobj.execute(get_details,(student_id))
    student_data=cursorobj.fetchone()
    print(student_data)
def s_update():
    update_by_id=input("enter student id  for update  :")
    student_name=input("enter student name  :")
    student_age=int(input("enter age for update  :"))
    update_query="update student_management set s_age =%s where s_id=%s and s_name=%s"
    cursorobj.execute(update_query,(student_age,update_by_id,student_name))
    pdbc_connection.commit()
    print("student details updated successfully  ")
def s_delet():
    delet_by_id=int(input("enter student id for deletion  :"))
    delet_by_name=input("enter student name for deletion :")
    deletion_quer="delete from student_management where s_id=%s and s_name=%s"
    cursorobj.execute(deletion_quer,(delet_by_id, delet_by_name))
    pdbc_connection.commit()
    print("student data delected successfully :")
while True:
    print("1 for add stuent data")
    print(" 2 for get student data")
    print(" 3 for update stuent data")
    print(" 4 for delet student data")
    
    option=int(input("enter your option    :"))
    
    if option==1:
        s_add()
    if option==2:
        s_get()
    
    if option==3:
        s_update()
    if option==4:
        s_delet()
    if option>4:
        print("chose given options only ")