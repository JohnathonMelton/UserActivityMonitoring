from db_connect import get_connection

def add_user(username, role):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO users (username, role) VALUES (%s, %s)"
    cursor.execute(query(username, role))
    conn.commit()
    conn.close()