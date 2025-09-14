from db_connect import get_connection

def most_failed_logins():
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT u.username, COUNT(*) as failures
        FROM activity_logs a
        JOIN users u ON a.user_id = u.id
        WHERE a.activity = 'failed_login'
        GROUP BY u.username
        ORDER BY failures DESC;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

def after_hours_access():
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT u.username, a.activity, a.timestamp
        FROM activity_logs a
        JOIN users u ON a.user_id = u.id
        WHERE HOUR(a.timestamp) NOT BETWEEN 9 AND 17;
    """
    cursor.execute(query)
    results = cursor.fetchall()
    conn.close()
    return results

if __name__ == "__main__":
    print("Most Failed Logins:", most_failed_logins())
    print("After Hours Access:", after_hours_access())