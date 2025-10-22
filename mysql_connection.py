# asentaa mysql.connector -moduuli

# (jos uv ei asennettu:)
    # winget install --id=astral-sh.uv -e
    # uv init
    # uv add mysql.connector

# aja komennolla
# uv run mysql.connection.py

import mysql.connector 
import secret

try: 
    conn = mysql.connector.connect(
        host="localhost",
        user=secret.USERNAME,
        password=secret.PASSWORD
        #database="" # jos database määritetty
    )

    if conn.is_connected():
        print("yhteys muodostettiin")
    
    print(conn.get_server_info())
except:
    print("yhteys ei onnistunut")
""" finally:
    if conn.is_connected():
        conn.close()
        print("yhteys suljettu") """


