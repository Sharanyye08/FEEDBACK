import sqlite3
connection = sqlite3.connect("feedback.db")
cursor = connection.cursor()
cmd = """
    CREATE TABLE IF NOT EXISTS FEEDBACK(
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        FULLNAME TEXT NOT NULL,
        USN VARCHAR(10) NOT NULL,
        CONTACT VARCHAR(10) NOT NULL,
        EMAIL TEXT NOT NULL,
        MESSAGE TEXT NOT NULL
)
"""
cursor.execute(cmd)
connection.commit()

cmd= "INSERT INTO FEEDBACK(FULLNAME,USN,CONTACT,EMAIL,MESSAGE)VALUES(?,?,?,?,?)"
#cursor.execute(cmd,('Sharanyye','4MW23AD041',7483432795,'sharanyye.23ad041@sode-edu.in','Great Experience'))
connection.commit()

f=cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)

connection.close()