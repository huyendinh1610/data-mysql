import mysql_connection as db

cursor = db.conn.cursor()

title = input('')



sql = f"select * from movies where title= '{title}'"
cursor.execute(sql)

# jos käyttäjä syöttäisi titleksi: OR 1 = 1 --
# select * from movies where title = or 1 = 1 --

