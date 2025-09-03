import sqlite3 as sql
import pandas as pd

conn = sql.connect("database.sqlite")
print("Oppend db successfully")


conn.execute("DROP TABLE IF EXISTS class_10;")

conn.execute(
    """
    CREATE TABLE IF NOT EXISTS class_10(
    SNO INTEGER PRIMARY KEY AUTOINCREMENT,
    Name TEXT NOT NULL,
    AGE INT DEFAULT(15),
    Gender TEXT NOT NULL,
    Email TEXT NOT NULL,
    Contact_n TEXT NOT NULL
    );
    """
)

print("Table created successfully")

conn.execute(
    """
    INSERT INTO class_10 (Name,AGE,Gender,Email,Contact_n) \
    VALUES ("Allen",14,"Male", "allen@gmail.com","8197348123");
    """
)

conn.execute(
    """
    INSERT INTO class_10 (Name,AGE,Gender,Email,Contact_n) \
    VALUES ("Aisha",14,"Female", "Aisha@gmail.com","132413794");
    """
)

conn.execute(
    """
    INSERT INTO class_10 (Name,AGE,Gender,Email,Contact_n) \
    VALUES ("Jeff",15,"Male", "MynamesJeff@gmail.com","3547457654");
    """
)

conn.commit()
print("Records created successfully")

class_10d = pd.read_sql(
    """ 
    SELECT * FROM class_10;
    """,conn
)

print(class_10d)