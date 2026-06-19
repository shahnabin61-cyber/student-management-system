import sqlite3
def connect_db():
    return sqlite3.connect("students.db")
#cursor.execute("DROP TABLE IF EXISTS students")

def add_student():
 
    conn = connect_db()
    cursor = conn.cursor()
    print("\n --- Add New Student ---")
    name = input("Enter Student Name:").strip()
    try:
        marks = int(input("Enter Student Marks:"))
        if  marks<0 or marks > 100:
            print("Invalid! Enter Input 0 to 100")
            return

        section = input("Enter Section Of Student:").strip().upper()
        if not section:
           print("Section Cannot BE Empty")
           return
        cursor.execute(" INSERT INTO students(name,marks,section) VALUES(?,?,?)",(name, marks, section))
        conn.commit()
        print("Data saved successfully")
    except ValueError:
        print("❌ Error: Marks must be a number!")
    except sqlite3.IntegrityError:
        print(f"⚠️ Error: '{name}' already exists!")

    finally:
        conn.close()

def view_students():
    conn= connect_db()
    cursor = conn.cursor()
    print("\n📊 --- Student Leaderboard ---")
     
    cursor.execute("SELECT *FROM students ORDER BY marks DESC")
    records = cursor.fetchall()

    if not records:
        print("NO records Found")
    
    for row in records:
        print(f"ID: {row[0]} | Name: {row[1]:<10} | Marks: {row[2]} | Section: {row[3]}")

    conn.close()

def update_marks():
    conn= connect_db()
    cursor = conn.cursor()
    print("\n🔄 --- Update Student Marks ---")
    name = input("Enter name of students to update:").strip()
    cursor.execute("SELECT * FROM students WHERE name = ?",(name,))
    if not cursor.fetchone():
        print(f"Student {name} not found!!")
        conn.close()
        return

    try:
        new_marks = int (input("Enter new marks to update:"))
        if new_marks<0 or new_marks>100:
            print("Invalid input")
            
            return
        new_section = input("Enter new section to update:").strip().upper()
        cursor.execute("UPDATE students SET marks =?,section = ? WHERE name=?",(new_marks, new_section,name))
        conn.commit()
        print(f"✅ Success: Updated {name}'s record.")

    except ValueError:
        print("Input must be number")
    
    finally:
        conn.close()

def delete_student():
    conn =connect_db()
    cursor = conn.cursor()
    print("\n❌ --- Delete Student Record ---")
    name = input("Enter student name to delete:").strip()
    
    
    try:
        
        cursor.execute("SELECT * FROM students WHERE name = ?",(name,))

        if not cursor.fetchone():
           print(f"Student {name} not found!!")
           conn.close()
           return

        cursor.execute("DELETE FROM students WHERE name = ?",(name,))
        conn.commit()
        print("Student successfully deleted from database")
    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")

    finally:
        conn.close()

        
def get_analystics():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n📊 --- Quick Class Analytics ---")

    cursor.execute("SELECT AVG(marks), MAX(marks), MIN(marks), COUNT(*) FROM students")
    result  = cursor.fetchone()

    if result[3]==0:
        print(" No data found in Database")
    else:
        cursor.execute("SELECT name FROM students WHERE marks==(SELECT MAX(marks) FROM students)")
        Topper_name = cursor.fetchone()[0]
        print(f"Total Students : {result[3]}")
        print(f"Average Marks  : {result[0]:.2f} ") 
        print(f"Highest Marks  : {result[1]} | {Topper_name}")
        print(f"Lowest Marks   : {result[2]}")

        print("\n🏢 --- SECTION-WISE PERFORMANCE (AVG > 85) ---")
        
        cursor.execute("""
          SELECT section, COUNT(*), AVG(marks)
          FROM students
          GROUP BY section
          HAVING AVG(marks)>85
          ORDER BY AVG(marks) DESC
        
        """)
        group_result = cursor.fetchall()
        if not group_result:
            print("No Section Have average Marks Above 85")

        for row in group_result:
            print(f"Section: {row[0]} | Enrolled: {row[1]} | Section avg: {row[2]:.2f}")

    conn.close()
def search_student():
    conn = connect_db()
    cursor = conn.cursor()
    print("\n🔍 --- Search Student (Smart Lookup) ---")
    name = input("Enter Student Name to Search:").strip()
    search_term = f"%{name}%"
    cursor.execute("SELECT * FROM students WHERE name LIKE ?", (search_term,))
    results = cursor.fetchall()
    print("\n🔎 --- Search Results ---")
    if not results:
        print(f"No student found containing '{name}'")
    else:
        for row in results:
            print(f"ID: {row[0]} | Name: {row[1]:<10} | Marks: {row[2]} | Section: {row[3]}")
            
    conn.close()


def menu():
    conn = connect_db()
    cursor = conn.cursor()
    cursor.execute(""" 
    CREATE TABLE IF NOT EXISTS students(
     id INTEGER PRIMARY KEY,
     name TEXT NOT NULL UNIQUE COLLATE NOCASE,
     marks INTEGER,
     section TEXT
     )
    """)
    conn.commit()
    conn.close()
    
    while True:
        print("\n==============================")
        print("🎓 STUDENT MANAGEMENT SYSTEM 🎓")
        print("==============================")
        print("1. Add Student (Insert)")
        print("2. View Students (Select)")
        print("3. Update Marks (Update)")
        print("4. Delete Student (Delete)")
        print("5. Get Analytics")
        print("6. search student")
        print("7.Exit Mode")
        

        choice = input("\nEnter your choice (1-7): ")
        
        if choice == '1':
            add_student()
        elif choice == '2':
            view_students()
        elif choice == '3':
            update_marks()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            get_analystics()

        elif choice == '6':
            search_student()
            
        elif choice == '7':
            print("\nThank you for using the system. Goodbye! 👋")
            break
        else:
            print("❌ Invalid choice! Please enter a number from 1 to 7.")


menu()