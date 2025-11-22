import sqlite3
connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cmd = """
    CREATE TABLE IF NOT EXISTS STUDENT(
        FULLNAME TEXT NOT NULL,
        USN VARCHAR(10) PRIMARY KEY,
        BRANCH VARCHAR(10) NOT NULL,
        SEM INTEGER NOT NULL,
        CGPA DOUBLE NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()

cmd= "INSERT INTO STUDENT(FULLNAME,USN,BRANCH,SEM,CGPA)VALUES(?,?,?,?,?)"
#cursor.execute(cmd,('Sharanyye','4MW23AD041','AI-DS',5,7.9))
connection.commit()

f=cursor.execute("SELECT * FROM STUDENT").fetchall()
print(f)

r=cursor.execute("SELECT * FROM STUDENT WHERE BRANCH=? & USN = ? ",('AI-DS','4MW23AD041',)).fetchall()
print(r)

connection.close()