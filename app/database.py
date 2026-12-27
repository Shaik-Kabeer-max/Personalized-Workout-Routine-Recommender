import sqlite3
import pandas as pd

from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "data" / "workout.db"


# Database connection
def get_connection():

    connection = sqlite3.connect(DB_PATH)

    return connection


# Create workouts table
def create_table():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS workouts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            activity TEXT,
            planned_duration_minutes INTEGER,
            available_time_minutes INTEGER,
            completed INTEGER,
            workout_date TEXT,
            preferred_activity TEXT
        )
    """)

    connection.commit()

    connection.close()


# Insert a new workout
def insert_workout(
    user_id,
    activity,
    planned_duration,
    available_time,
    completed,
    workout_date,
    preferred_activity
):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO workouts (
            user_id,
            activity,
            planned_duration_minutes,
            available_time_minutes,
            completed,
            workout_date,
            preferred_activity
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        user_id,
        activity,
        planned_duration,
        available_time,
        completed,
        workout_date,
        preferred_activity
    ))

    connection.commit()

    connection.close()


# Get workouts of a particular user
def get_user_workouts(user_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM workouts
        WHERE user_id = ?
    """, (user_id,))

    workouts = cursor.fetchall()

    connection.close()

    return workouts


# Import CSV data into SQLite database
def import_csv_to_db():

    csv_path = BASE_DIR / "data" / "workout_data.csv"

    df = pd.read_csv(csv_path)

    connection = get_connection()

    cursor = connection.cursor()

    # Check whether data already exists
    cursor.execute("SELECT COUNT(*) FROM workouts")

    if cursor.fetchone()[0] > 0:

        print("Database already contains workout records!")

        connection.close()

        return

    # Select required columns
    df = df[
        [
            "user_id",
            "activity",
            "planned_duration_minutes",
            "available_time_minutes",
            "completed",
            "workout_date",
            "preferred_activity"
        ]
    ]

    # Insert CSV records into database
    df.to_sql(
        "workouts",
        connection,
        if_exists="append",
        index=False
    )

    connection.close()

    print("CSV Data Imported Successfully!")