import os

import mysql.connector
from dotenv import load_dotenv


load_dotenv()


def connect_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER", "root"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "ChessPGNDatabase")
    )


if __name__ == "__main__":
    connection = connect_db()
    print("Connected successfully!")

    cursor = connection.cursor()
    cursor.execute("SELECT COUNT(*) FROM Games;")

    result = cursor.fetchone()
    print(f"Games in database: {result[0]}")

    cursor.close()
    connection.close()

    print("Connection closed.")