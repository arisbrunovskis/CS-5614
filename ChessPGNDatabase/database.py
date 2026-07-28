import mysql.connector

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="YOUR_PRIVATE_PASSWORD_HERE",
        database="ChessPGNDatabase"
    )

if __name__ == "__main__":
    connection = connect_db()
    print("✅ Connected successfully!")

    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM Games;")

    result = cursor.fetchone()

    print(f"Games in database: {result[0]}")

    cursor.close()
    connection.close()

    print("Connection closed.")