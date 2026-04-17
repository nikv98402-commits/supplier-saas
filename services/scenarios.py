import json
from db import get_connection


def save_scenario(user, name, data):

    conn = get_connection()
    c = conn.cursor()

    c.execute(
        "INSERT INTO scenarios (user, name, data) VALUES (?, ?, ?)",
        (user, name, json.dumps(data))
    )

    conn.commit()
    conn.close()


def load_scenarios(user):

    conn = get_connection()
    c = conn.cursor()

    c.execute(
        "SELECT name, data FROM scenarios WHERE user=?",
        (user,)
    )

    rows = c.fetchall()
    conn.close()

    return [(r[0], json.loads(r[1])) for r in rows]