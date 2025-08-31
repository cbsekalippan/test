import sqlite3
conn=sqlite3.connect('demo.db')
cursor=conn.cursor()
cursor.execute('''
            CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY AUTOINCREMENT,name VARCHAR(30),age INTEGER)''')
def in_student(name, age):
    cursor.execute('''INSERT INTO students(name, age) VALUES(?, ?)''', (name, age))
    conn.commit()
    print("Inserted successfully!")
def view_students():
    cursor.execute('''SELECT* FROM students
                   ''')
    rows=cursor.fetchall()
    for row in rows:
        print(row)
def main():
    while True:
        print("1.add student")
        print("2.view students")
        print("3.exit")
        choice=input("\nenter your chioce :")
        if choice=="1":
            name=(input("name:"))
            age=int(input("age"))
            in_student(name,age)
        elif choice=="2":
            view_students()
        elif choice=="3":
            print("existing")
            break
        else:
            print("invalid choice!")
        
    conn.close()

main()

           