import mysql_connection as db

def create_db():
    cursor = db.conn.cursor()
    cursor.execute("create database dbTest")
    db.conn.commit()

def create_table():
    cursor = db.conn.cursor() 
    cursor.execute("use dbTest")
    cursor.execute("create table employees (id int primary key auto_increment, name text)")
    db.conn.commit()

def insert_data(name):
    cursor = db.conn.cursor() 
    cursor.execute("use dbTest")
    sql = f"insert into employees(name) values(%s)" ## diff with sqlite placeholder: ?, mysql: %s
    cursor.execute(sql, (name,))
    db.conn.commit()

def load_data():
    cursor = db.conn.cursor() 
    cursor.execute("use dbTest")
    sql = f"select * from employees" 
    cursor.execute(sql)
    results = cursor.fetchall()
    for rs in results:
        print(rs)

def update_data(id: int, newName):
    cursor = db.conn.cursor() 
    cursor.execute("use dbTest")
    sql = f"update employees set name = %s where id=%s" 
    cursor.execute(sql, (newName, id))
    db.conn.commit()

#SQLAlchemy
def main():
    #create_db("dbTest")
    #create_table()
    #insert_data("Alex")
    #load_data()
    update_data(1,"olemassa uusi nimi tässä")

if __name__ == "__main__":
    try:
        main()
    finally:
        if db.conn.is_connected(): db.conn.close()

