import sqlite3
connection = sqlite3.connect("feedback.db")
cursor = connection.cursor()
cmd = """
    CREATE TABLE IF NOT EXISTS FEEDBACK(
        id integer primary key,
        fullname text not null,
        usn varchar(10) not null,
        contact varchar(10) not null,
        email text not null,
        message text not null
    )
"""
cursor.execute(cmd)
connection.commit()

cmd =  "INSERT INTO FEEDBACK(fullname, usn, contact, email, message) values(?,?,?,?,?)"
cursor.execute(cmd,('Preksha','4MW23AD031','9148714549','prekshapsalian3@gmail.com','This is a good time to learn Devops!'))
connection.commit()
f=cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)
connection.close()
                                                                       