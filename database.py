import sqlite3

# =========================================================
# DATABASE CONNECTION
# =========================================================

conn = sqlite3.connect(
    "triagex.db",
    check_same_thread=False
)

cursor = conn.cursor()

# =========================================================
# CREATE TABLE
# =========================================================

cursor.execute("""

CREATE TABLE IF NOT EXISTS patient_history (

    id INTEGER PRIMARY KEY AUTOINCREMENT,

    symptoms TEXT,

    severity TEXT,

    score INTEGER,

    recommendation TEXT,

    ai_response TEXT,

    language TEXT,

    emergency TEXT,

    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP

)

""")

conn.commit()

# =========================================================
# SAVE PATIENT HISTORY
# =========================================================

def save_patient_history(

    symptoms,
    severity,
    score,
    recommendation,
    ai_response,
    language,
    emergency

):

    cursor.execute("""

    INSERT INTO patient_history (

        symptoms,
        severity,
        score,
        recommendation,
        ai_response,
        language,
        emergency

    )

    VALUES (?, ?, ?, ?, ?, ?, ?)

    """, (

        symptoms,
        severity,
        score,
        recommendation,
        ai_response,
        language,
        emergency

    ))

    conn.commit()

# =========================================================
# GET HISTORY
# =========================================================

def get_history():

    cursor.execute("""

    SELECT * FROM patient_history
    ORDER BY timestamp DESC

    """)

    return cursor.fetchall()