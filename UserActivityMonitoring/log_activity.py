from db_connect import get_connection
import datetime

def log_activity(user_id, activity, ip_address="127.0.0.1"):
    conn = get_connection()
    cursor = conn.cursor()
    query = """INSERT INTO activity_logs (user_id, activity, ip_address, timestamp) VALUES (%s, %s, %s, %s)"""
    cursor.execute(query, (user_id, activity, ip_address, datetime.datetime.now()))
    conn.commit()
    conn.close()