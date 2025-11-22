import sqlite3
connection = sqlite3.connect("student.db")
cursor = connection.cursor()
cmd = """
    CREATE TABLE IF NOT EXISTS FEEDBACK(
        fullname text not null,
        usn varchar(10) not null,
        branch varchar(10) not null,
        cgpa float not null,
        email text not null
    )
"""
cursor.execute(cmd)
connection.commit()

cmd =  "INSERT INTO FEEDBACK(fullname, usn, branch, cgpa, email) values(?,?,?,?,?)"
cursor.execute(cmd,('Preksha','4MW23AD031','AIDS','9.0','prekshapsalian@gmail.com'))
connection.commit()
f=cursor.execute("SELECT * FROM FEEDBACK").fetchall()
print(f)
r=cursor.execute("select * from FEEDBACK where fullname = ?",('Preksha',)).fetchall()
print(r)
connection.close()
                                                                       