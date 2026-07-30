import sqlite3

# This connects to 'contacts.db' and creates the correct columns
connection = sqlite3.connect('contacts.db')
cursor = connection.cursor()

cursor.execute("DROP TABLE IF EXISTS users")


command1 = """
CREATE TABLE IF NOT EXISTS contacts (
    contact_id INTEGER PRIMARY KEY AUTOINCREMENT, 
    name TEXT, 
    email TEXT, 
    number TEXT
)
"""


cursor.execute("SELECT * FROM contacts")
contacts = cursor.fetchall()
print(contacts)

cursor.execute(command1)
connection.commit()
connection.close()
