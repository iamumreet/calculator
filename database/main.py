import sqlite3
conn = sqlite3.connect("database/movie.sqlite3")
myCur = conn.cursor()

#def create_table():
myCur.execute("""
CREATE TABLE IF NOT EXISTS crew (
                  id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT NOT NULL,
                  role TEXT NOT NULL,
                  email TEXT NOT NULL,
                  phone TEXT NOT NULL 
                )
                  """)
conn.commit()
print("Table created successfully")

#create_table()

def insert_data(name, role, email, phone):
    myCur.execute(f"""
                  INSERT INTO crew(name, role, email, phone)
                  VALUES('{name}', '{role}', '{email}', '{phone}')""")
conn.commit()
print("Data inserted successfully")

name = input("Enter name: ")
role = input("Enter role: ")
email = input("Enter email: ")
phone = input("Enter phone: ")

insert_data(name, role, email, phone)

def show():
   data = myCur.execute("SELECT * FROM crew")
   data = data.fetchall()
   for row in data:
     print(row)
     show()

     def delete(id):
        myCur.execute(f"DELETE FROM crew WHERE id = {id}")
        conn.commit()
        print("Data deleted successfully")
        delete(1)

def update(id, name, role, email):
    myCur.execute(f"UPDATE crew SET name='{name}', role='{role}', email='{email}' WHERE id={id}")
    conn.commit()
    print("Data updated successfully")
    update (1, "John Doe", "Director", "john.doe@example.com")