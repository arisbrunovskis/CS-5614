import pandas as pd
import streamlit as st
import bcrypt
from datetime import date

from database import connect_db


st.set_page_config(
    page_title="Chess PGN Database",
    page_icon="♟️",
    layout="wide"
)

st.title("♟️ Chess PGN Database")


def authenticate_user(username, password):
    connection = connect_db()
    cursor = connection.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT UserID, Username, PasswordHash, Role
        FROM Users
        WHERE Username = %s
        """,
        (username.strip(),)
    )

    user = cursor.fetchone()
    cursor.close()
    connection.close()

    if not user:
        return None

    stored_hash = user["PasswordHash"]

    if isinstance(stored_hash, str):
        stored_hash = stored_hash.encode("utf-8")

    try:
        password_ok = bcrypt.checkpw(
            password.encode("utf-8"),
            stored_hash
        )
    except (ValueError, TypeError):
        password_ok = False

    return user if password_ok else None


def show_login():
    st.subheader("Login")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        login_button = st.form_submit_button("Login")

    if login_button:
        user = authenticate_user(username, password)

        if user:
            st.session_state["authenticated"] = True
            st.session_state["user_id"] = user["UserID"]
            st.session_state["username"] = user["Username"]
            st.session_state["role"] = user["Role"]
            st.rerun()
        else:
            st.error("Invalid username or password.")


if not st.session_state.get("authenticated", False):
    show_login()
    st.stop()


st.sidebar.success(
    f"Logged in as {st.session_state['username']} "
    f"({st.session_state['role']})"
)

if st.sidebar.button("Log out"):
    for key in ["authenticated", "user_id", "username", "role"]:
        st.session_state.pop(key, None)
    st.rerun()

IS_ADMIN = st.session_state.get("role", "user").lower() == "admin"

if IS_ADMIN:
    st.info("Admin account: full Create, Read, Update, and Delete access.")
else:
    st.info(
        "Standard user account: Read and Create access. "
        "Update and Delete are restricted to administrators."
    )


def get_games():
    connection = connect_db()

    query = """
        SELECT
            g.GameID,
            u.Username,
            o.OpponentName,
            op.OpeningName,
            tc.TimeControlType,
            e.EventName,
            g.GameDate,
            g.PlayerColor,
            g.Result,
            g.UserRating,
            g.OpponentRating,
            g.NumberOfMoves,
            g.Termination
        FROM Games g
        JOIN Users u
            ON g.UserID = u.UserID
        JOIN Opponents o
            ON g.OpponentID = o.OpponentID
        JOIN Openings op
            ON g.OpeningID = op.OpeningID
        JOIN TimeControls tc
            ON g.TimeControlID = tc.TimeControlID
        JOIN Events e
            ON g.EventID = e.EventID
        ORDER BY g.GameID;
    """

    games = pd.read_sql(query, connection)
    connection.close()

    return games



def get_lookup_table(table_name, id_column, label_column):
    allowed = {
        ("Openings", "OpeningID", "OpeningName"),
        ("TimeControls", "TimeControlID", "TimeControlType"),
        ("Events", "EventID", "EventName"),
    }

    if (table_name, id_column, label_column) not in allowed:
        raise ValueError("Unsupported lookup table")

    connection = connect_db()
    query = f"SELECT {id_column}, {label_column} FROM {table_name} ORDER BY {id_column};"
    data = pd.read_sql(query, connection)
    connection.close()
    return data


def insert_game(
    user_id, opponent_id, opening_id, time_control_id, event_id,
    game_date, player_color, outcome, user_rating, opponent_rating,
    number_of_moves, termination
):
    if outcome == "Win":
        result = "1-0" if player_color == "White" else "0-1"
    elif outcome == "Loss":
        result = "0-1" if player_color == "White" else "1-0"
    else:
        result = "1/2-1/2"

    connection = connect_db()
    cursor = connection.cursor()

    try:
        cursor.execute(
            """
            INSERT INTO Games (
                UserID, OpponentID, OpeningID, TimeControlID, EventID,
                GameDate, PlayerColor, Result, UserRating, OpponentRating,
                NumberOfMoves, Termination, PGNText, DateImported
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NOW())
            """,
            (
                user_id, opponent_id, opening_id, time_control_id, event_id,
                game_date, player_color, result, user_rating, opponent_rating,
                number_of_moves, termination, "Manual entry"
            )
        )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        cursor.close()
        connection.close()

def get_opponents():
    connection = connect_db()

    query = """
        SELECT
            OpponentID,
            OpponentName,
            Platform
        FROM Opponents
        ORDER BY OpponentID;
    """

    opponents = pd.read_sql(query, connection)
    connection.close()

    return opponents


def get_deletable_opponents():
    connection = connect_db()

    query = """
        SELECT
            o.OpponentID,
            o.OpponentName,
            o.Platform
        FROM Opponents o
        LEFT JOIN Games g
            ON o.OpponentID = g.OpponentID
        WHERE g.GameID IS NULL
        ORDER BY o.OpponentID;
    """

    opponents = pd.read_sql(query, connection)
    connection.close()

    return opponents


def get_total_games():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM Games;")
    total = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return total


def get_average_user_rating():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT AVG(UserRating) FROM Games;")
    average = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return average


def get_max_user_rating():
    connection = connect_db()
    cursor = connection.cursor()

    cursor.execute("SELECT MAX(UserRating) FROM Games;")
    maximum = cursor.fetchone()[0]

    cursor.close()
    connection.close()

    return maximum


def get_results_summary():
    connection = connect_db()

    query = """
        SELECT
            Result,
            COUNT(*) AS Total
        FROM Games
        GROUP BY Result
        ORDER BY Result;
    """

    results = pd.read_sql(query, connection)
    connection.close()

    return results


# Database connection test
try:
    connection = connect_db()

    if connection.is_connected():
        st.success("Successfully connected to ChessPGNDatabase!")

    connection.close()

except Exception as error:
    st.error(f"Database connection failed: {error}")
    st.stop()


# Aggregate statistics
st.header("Database Statistics")

try:
    total_games = get_total_games()
    average_rating = get_average_user_rating()
    max_rating = get_max_user_rating()
    results_summary = get_results_summary()

    column1, column2, column3, column4 = st.columns(4)

    with column1:
        st.metric(
            label="Total Games",
            value=total_games
        )

    with column2:
        st.metric(
            label="Average User Rating",
            value=f"{average_rating:.1f}"
        )

    with column3:
        st.metric(
            label="Highest User Rating",
            value=max_rating if max_rating is not None else "N/A"
        )

    with column4:
        st.metric(
            label="Different Result Types",
            value=len(results_summary)
        )

    st.subheader("Games by Result")

    st.dataframe(
        results_summary,
        use_container_width=True,
        hide_index=True
    )

except Exception as error:
    st.error(f"Could not load statistics: {error}")


# Display games
st.divider()
st.header("Games")

try:
    games = get_games()

    st.dataframe(
        games,
        use_container_width=True,
        hide_index=True
    )

    st.info(f"Total games currently displayed: {len(games)}")

except Exception as error:
    st.error(f"Could not load games: {error}")


# Insert game
st.divider()
st.header("Add New Game")
st.caption(
    "Add a game here to demonstrate live changes to COUNT, AVG, and MAX statistics."
)

try:
    opponents_for_game = get_opponents()
    openings = get_lookup_table("Openings", "OpeningID", "OpeningName")
    time_controls = get_lookup_table("TimeControls", "TimeControlID", "TimeControlType")
    events = get_lookup_table("Events", "EventID", "EventName")

    if (
        opponents_for_game.empty
        or openings.empty
        or time_controls.empty
        or events.empty
    ):
        st.warning(
            "Add at least one opponent, opening, time control, and event before adding a game."
        )
    else:
        opponent_options = {
            f"{int(row['OpponentID'])} - {row['OpponentName']}": int(row["OpponentID"])
            for _, row in opponents_for_game.iterrows()
        }
        opening_options = {
            f"{int(row['OpeningID'])} - {row['OpeningName']}": int(row["OpeningID"])
            for _, row in openings.iterrows()
        }
        time_control_options = {
            f"{int(row['TimeControlID'])} - {row['TimeControlType']}": int(row["TimeControlID"])
            for _, row in time_controls.iterrows()
        }
        event_options = {
            f"{int(row['EventID'])} - {row['EventName']}": int(row["EventID"])
            for _, row in events.iterrows()
        }

        with st.form("add_game_form"):
            selected_opponent = st.selectbox(
                "Opponent",
                list(opponent_options.keys())
            )
            selected_opening = st.selectbox(
                "Opening",
                list(opening_options.keys())
            )
            selected_time_control = st.selectbox(
                "Time Control",
                list(time_control_options.keys())
            )
            selected_event = st.selectbox(
                "Event",
                list(event_options.keys())
            )

            game_date = st.date_input("Game Date", value=date.today())
            player_color = st.selectbox("Your Color", ["White", "Black"])
            outcome = st.selectbox("Result", ["Win", "Loss", "Draw"])

            rating_col1, rating_col2 = st.columns(2)
            with rating_col1:
                user_rating = st.number_input(
                    "Your Rating",
                    min_value=0,
                    max_value=4000,
                    value=2200,
                    step=1
                )
            with rating_col2:
                opponent_rating = st.number_input(
                    "Opponent Rating",
                    min_value=0,
                    max_value=4000,
                    value=2200,
                    step=1
                )

            number_of_moves = st.number_input(
                "Number of Moves",
                min_value=1,
                max_value=500,
                value=40,
                step=1
            )
            termination = st.selectbox(
                "Termination",
                ["Normal", "Checkmate", "Resignation", "Time", "Draw"]
            )

            add_game_button = st.form_submit_button("Add Game")

            if add_game_button:
                try:
                    insert_game(
                        st.session_state["user_id"],
                        opponent_options[selected_opponent],
                        opening_options[selected_opening],
                        time_control_options[selected_time_control],
                        event_options[selected_event],
                        game_date,
                        player_color,
                        outcome,
                        int(user_rating),
                        int(opponent_rating),
                        int(number_of_moves),
                        termination
                    )
                    st.success(
                        f"Game added successfully: {outcome}, rating {int(user_rating)}."
                    )
                    st.rerun()
                except Exception as error:
                    st.error(f"Game insert failed: {error}")

except Exception as error:
    st.error(f"Could not load Add Game form: {error}")


# Insert opponent
st.divider()
st.header("Add New Opponent")

with st.form("add_opponent_form"):
    opponent_name = st.text_input("Opponent Name")

    platform = st.selectbox(
        "Platform",
        ["Chess.com", "Lichess", "Other"],
        key="insert_platform"
    )

    insert_button = st.form_submit_button("Add Opponent")

    if insert_button:
        if opponent_name.strip() == "":
            st.error("Please enter an opponent name.")

        else:
            connection = None
            cursor = None

            try:
                connection = connect_db()
                cursor = connection.cursor()

                query = """
                    INSERT INTO Opponents (
                        OpponentName,
                        Platform
                    )
                    VALUES (%s, %s)
                """

                cursor.execute(
                    query,
                    (opponent_name.strip(), platform)
                )

                connection.commit()

                st.success(
                    f"{opponent_name.strip()} was successfully added!"
                )

                st.rerun()

            except Exception as error:
                if connection:
                    connection.rollback()

                st.error(f"Insert failed: {error}")

            finally:
                if cursor:
                    cursor.close()

                if connection:
                    connection.close()


# Display opponents
st.subheader("Opponents")

try:
    opponents = get_opponents()

    st.dataframe(
        opponents,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        f"Total opponents currently displayed: {len(opponents)}"
    )

except Exception as error:
    st.error(f"Could not load opponents: {error}")


if IS_ADMIN:
    # Update opponent
    st.divider()
    st.header("Update Opponent")

    try:
        opponents = get_opponents()

        if opponents.empty:
            st.info("No opponents are available to update.")

        else:
            update_options = {
                f"{int(row['OpponentID'])} - {row['OpponentName']}": row
                for _, row in opponents.iterrows()
            }

            selected_update = st.selectbox(
                "Select an opponent to update",
                list(update_options.keys()),
                key="update_opponent_select"
            )

            selected_row = update_options[selected_update]

            current_name = selected_row["OpponentName"]
            current_platform = selected_row["Platform"]

            platforms = [
                "Chess.com",
                "Lichess",
                "Other"
            ]

            if current_platform in platforms:
                platform_index = platforms.index(current_platform)
            else:
                platform_index = 2

            with st.form("update_opponent_form"):
                updated_name = st.text_input(
                    "Updated Opponent Name",
                    value=current_name
                )

                updated_platform = st.selectbox(
                    "Updated Platform",
                    platforms,
                    index=platform_index,
                    key="update_platform"
                )

                update_button = st.form_submit_button(
                    "Update Opponent"
                )

                if update_button:
                    if updated_name.strip() == "":
                        st.error("Opponent name cannot be empty.")

                    else:
                        connection = None
                        cursor = None

                        try:
                            connection = connect_db()
                            cursor = connection.cursor()

                            cursor.execute(
                                """
                                UPDATE Opponents
                                SET
                                    OpponentName = %s,
                                    Platform = %s
                                WHERE OpponentID = %s
                                """,
                                (
                                    updated_name.strip(),
                                    updated_platform,
                                    int(selected_row["OpponentID"])
                                )
                            )

                            connection.commit()

                            if cursor.rowcount == 0:
                                st.warning(
                                    "No changes were made."
                                )
                            else:
                                st.success(
                                    "Opponent updated successfully!"
                                )
                                st.rerun()

                        except Exception as error:
                            if connection:
                                connection.rollback()

                            st.error(f"Update failed: {error}")

                        finally:
                            if cursor:
                                cursor.close()

                            if connection:
                                connection.close()

    except Exception as error:
        st.error(f"Could not load update options: {error}")



else:
    st.divider()
    st.header("Update Opponent")
    st.warning("Only administrators can update opponents.")


if IS_ADMIN:
    # Delete opponent
    st.divider()
    st.header("Delete Opponent")

    try:
        deletable_opponents = get_deletable_opponents()

        if deletable_opponents.empty:
            st.info(
                "There are no opponents available to delete. "
                "Add a new opponent first."
            )

        else:
            delete_options = {
                f"{int(row['OpponentID'])} - {row['OpponentName']}":
                int(row["OpponentID"])
                for _, row in deletable_opponents.iterrows()
            }

            selected_delete = st.selectbox(
                "Select an opponent to delete",
                list(delete_options.keys()),
                key="delete_opponent_select"
            )

            st.warning(
                "This list only contains opponents that are not "
                "connected to a game."
            )

            if st.button(
                "Delete Opponent",
                type="primary"
            ):
                opponent_id = delete_options[selected_delete]

                connection = None
                cursor = None

                try:
                    connection = connect_db()
                    cursor = connection.cursor()

                    cursor.execute(
                        """
                        DELETE FROM Opponents
                        WHERE OpponentID = %s
                        """,
                        (opponent_id,)
                    )

                    connection.commit()

                    if cursor.rowcount == 0:
                        st.warning("No opponent was deleted.")

                    else:
                        st.success(
                            "Opponent deleted successfully!"
                        )
                        st.rerun()

                except Exception as error:
                    if connection:
                        connection.rollback()

                    st.error(f"Delete failed: {error}")

                finally:
                    if cursor:
                        cursor.close()

                    if connection:
                        connection.close()

    except Exception as error:
        st.error(f"Could not load delete options: {error}")
else:
    st.divider()
    st.header("Delete Opponent")
    st.warning("Only administrators can delete opponents.")