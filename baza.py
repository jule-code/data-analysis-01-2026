import sqlite3 # ne e serverska baza se cuva vo file za ednostavni operacii

# .db ekstenzija za sqlite

conn = sqlite3.connect("baza.db")
cursor = conn.cursor()

cursor.execute("""
               CREATE TABLE if not exists users(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               name TEXT,
               email TEXT
               )
""")
conn.commit()

#vnesuvanje na podatoci vo bazata

# users = [
#     ("Bojan", "mail@example.com"),
#     ("Jovan", "mail@example.com"),
#     ("Ana", "mail@example.com"),
#     ("Jana", "mail@example.com")
# ]

# cursor.executemany("""
#                insert into users (name,email) values (?,?)
#                """,
#                users)
# conn.commit()



# kako da zememe podatoci od bazata

# cursor.execute("select * from users")
# rows = cursor.fetchall()
# print(rows)
# for row in rows: 
#     print(f"Name: {row[1]}, Email: {row[2]}")


# kako da briseme i menuvame

# cursor.execute("Delete from users where name = ?",("Bojan",))
# conn.commit()
# conn.close() # zatvoranje na konekcija so bazata 

# with sqlite3.connect("baza.db") as conn:
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM users")
#     rows = cursor.fetchall()
#     for row in rows:
#         print(f"Name: {row[1]}, Email:{row[2]}")
# print("Konekcijata e zatvorena!!!")


# Zadaca 1: Da se kreira programa vo koja ke imame konekcija so baza na podatoci vo koja ke mozeme da belezime obvrski sto ke treba da gi zavrsime. Vo tabelata todo da imame koloni po vas izbor. Da se vnesat 5 redoci na pocetok, potoa korisnikot da bide prasan da vnese eden red, I za kraj da se ispecatat site podatoci od bazata.
#Bonus: Korisnikot da moze da izbere koe todo da go izbrise od bazata



import sqlite3

# Konekcija so baza
conn = sqlite3.connect("baza.db")
cursor = conn.cursor()

# Kreiranje tabela
cursor.execute("""
CREATE TABLE IF NOT EXISTS todo(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    priority TEXT,
    due_date TEXT
)
""")
conn.commit()

# Proverka dali tabelata e prazna (seeding samo ednas)
cursor.execute("SELECT COUNT(*) FROM todo")
count = cursor.fetchone()[0]

if count == 0:
    todos = [
        ("Ucenje Python", "Da se zavrsi lekcija za sqlite3", "High", "20-02-2026"),
        ("Vezbanje", "30 minuti kardio", "Medium", "17-02-2026"),
        ("Kupuvanje", "Kupuvanje namirnici", "Low", "18-02-2026"),
        ("Proekt", "Rabota na fakultetski proekt", "High", "25-02-2026"),
        ("Citanje", "Procitaj 20 strani od kniga", "Low", "19-02-2026")
    ]

    cursor.executemany("""
    INSERT INTO todo(title, description, priority, due_date)
    VALUES (?, ?, ?, ?)
    """, todos)

    conn.commit()

# Vnes od korisnik
print("\n=== Vnesi nova obvrska ===")
title = input("Naslov: ")
description = input("Opis: ")
priority = input("Prioritet (Low/Medium/High): ")
due_date = input("Rok (DD-MM-YYYY): ")

cursor.execute("""
INSERT INTO todo(title, description, priority, due_date)
VALUES (?, ?, ?, ?)
""", (title, description, priority, due_date))

conn.commit()

# Pecatenje na site podatoci
print("\n=== Site obvrski vo bazata ===")
cursor.execute("SELECT * FROM todo")
rows = cursor.fetchall()

for row in rows:
    print(f"ID: {row[0]}, Naslov: {row[1]}, Opis: {row[2]}, Prioritet: {row[3]}, Rok: {row[4]}")

# Bonus - Brisenje
choice = input("\nVnesi ID na obvrskata sto sakas da ja izbrises (ili Enter za preskok): ")

if choice != "":
    cursor.execute("DELETE FROM todo WHERE id = ?", (choice,))
    conn.commit()
    print("Obvrskata e izbrisana!")

    print("\n=== Preostanati obvrski ===")
    cursor.execute("SELECT * FROM todo")
    rows = cursor.fetchall()
    for row in rows:
        print(f"ID: {row[0]}, Naslov: {row[1]}, Opis: {row[2]}, Prioritet: {row[3]}, Rok: {row[4]}")

conn.close()
print("\nKonekcijata e zatvorena!")



#____________________________ SO PROMENA KODOT I POVRZAN SO TODO__________________




import sqlite3


def create_connection(dabase_name="baza.db"):
    conn = sqlite3.connect(dabase_name)
    cursor = conn.cursor()
    return conn, cursor

def create_tables():
    conn,cursor = create_connection()
    # Креирање табела todo
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS todo(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    description TEXT,
    priority TEXT,
    due_date TEXT
    )
    """)
    conn.commit()
    conn.close()

def insert_data(data, conn, cursor):
    if isinstance(data, list):
        cursor.executemany("""
            INSERT INTO todo(title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
        """, data)
    elif isinstance(data, tuple):
        cursor.execute("""
            INSERT INTO todo(title, description, priority, due_date)
            VALUES (?, ?, ?, ?)
        """, data)
    else:
        print("Ne validen podatok!!!")
    conn.commit()

def select_all_data(conn, cursor):
    # Печатење на сите податоци
    print("\n=== Site obvrski vo bazata ===")
    cursor.execute("SELECT * FROM todo")
    rows = cursor.fetchall()

    for row in rows:
        print(f"ID: {row[0]}, Naslov: {row[1]}, Opis: {row[2]}, Prioritet: {row[3]}, Rok: {row[4]}")