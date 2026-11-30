from datetime import datetime

from database.db import (
    get_connection,
    initialize_database
)


def save_research(topic, analysis):

    initialize_database()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            INSERT INTO research_history
            (topic, analysis, created_at)
            VALUES (?, ?, ?)
        """, (
            topic,
            analysis,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_all_research():

    initialize_database()

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, topic, created_at
            FROM research_history
            ORDER BY id DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def get_research_by_id(research_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT id, topic, analysis, created_at
            FROM research_history
            WHERE id = ?
        """, (research_id,))

        return cursor.fetchone()

    finally:
        connection.close()


def delete_research(research_id):

    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM research_history
            WHERE id = ?
        """, (research_id,))

        connection.commit()

        return cursor.rowcount > 0

    finally:
        connection.close()