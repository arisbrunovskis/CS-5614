import getpass
import bcrypt

from database import connect_db


def main():
    username = input("Username: ").strip()
    email = input("Email: ").strip()
    role = input("Role (admin/user): ").strip().lower()

    if role not in {"admin", "user"}:
        raise ValueError("Role must be 'admin' or 'user'.")

    password = getpass.getpass("Password: ")
    confirm = getpass.getpass("Confirm password: ")

    if password != confirm:
        raise ValueError("Passwords do not match.")

    password_hash = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            "SELECT UserID FROM Users WHERE Username = %s",
            (username,)
        )
        existing = cursor.fetchone()

        if existing:
            cursor.execute(
                """
                UPDATE Users
                SET Email = %s, PasswordHash = %s, Role = %s
                WHERE Username = %s
                """,
                (email, password_hash, role, username)
            )
            print(f"Updated {username} as {role}.")
        else:
            cursor.execute(
                """
                INSERT INTO Users (
                    Username,
                    Email,
                    PasswordHash,
                    DateCreated,
                    Role
                )
                VALUES (%s, %s, %s, NOW(), %s)
                """,
                (username, email, password_hash, role)
            )
            print(f"Created {username} as {role}.")

        connection.commit()

    except Exception:
        connection.rollback()
        raise

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    main()