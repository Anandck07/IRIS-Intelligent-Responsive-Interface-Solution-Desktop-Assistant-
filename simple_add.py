import sqlite3

name = input("Enter contact name: ").lower()
number = input("Enter phone number: ")

con = sqlite3.connect("jarvis.db")
cursor = con.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS contacts 
                 (id integer primary key, name VARCHAR(200), mobile_no VARCHAR(255), email VARCHAR(255))''')

cursor.execute("INSERT INTO contacts VALUES (null, ?, ?, ?)", (name, number, "null"))
con.commit()
con.close()

print(f"Added: {name} - {number}")
print(f"Now you can say: 'call {name}' or 'send message to {name}'")