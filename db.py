import sqlite3

def create_table():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
        CREATE TABLE IF NOT EXISTS patients(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            dob TEXT,
            email TEXT,
            glucose REAL,
            haemoglobin REAL,
            cholesterol REAL,
            remark TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_patient(data):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
        INSERT INTO patients(name, dob, email, glucose, haemoglobin, cholesterol, remark)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, data)

    conn.commit()
    conn.close()


def get_all_patients():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM patients")
    data = c.fetchall()

    conn.close()
    return data


def get_patient_by_id(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("SELECT * FROM patients WHERE id=?", (id,))
    data = c.fetchone()

    conn.close()
    return data


def update_patient(id, data):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("""
        UPDATE patients
        SET name=?, dob=?, email=?, glucose=?, haemoglobin=?, cholesterol=?, remark=?
        WHERE id=?
    """, (*data, id))

    conn.commit()
    conn.close()


def delete_patient(id):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()

    c.execute("DELETE FROM patients WHERE id=?", (id,))

    conn.commit()
    conn.close()