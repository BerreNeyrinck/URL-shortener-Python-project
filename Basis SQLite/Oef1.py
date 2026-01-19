import sqlite3
con = sqlite3.connect("Basis SQLite/tutorial.db")
cur = con.cursor()

# cur.execute("CREATE TABLE students (FirstName, LastName)")

cur.execute("INSERT INTO students VALUES ('Berre', 'Neyrinck'), ('Mathias', 'Vansteensel'), ('Kobe', 'Verelst')")
con.commit()

res = cur.execute("SELECT * FROM students")

print(res.fetchall())


# cur.execute("DROP TABLE students")
# print("DROPPED STUDENTS TABLE")