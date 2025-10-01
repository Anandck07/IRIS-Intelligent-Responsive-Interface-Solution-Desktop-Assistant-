import sqlite3

def view_contacts():
    try:
        con = sqlite3.connect("jarvis.db")
        cursor = con.cursor()
        
        cursor.execute("SELECT name, mobile_no FROM contacts")
        contacts = cursor.fetchall()
        
        if contacts:
            print(f"Saved contacts in Jarvis ({len(contacts)} total):")
            print("-" * 40)
            for i, (name, mobile) in enumerate(contacts, 1):
                print(f"{i}. {name.title()} - {mobile}")
        else:
            print("No contacts found in Jarvis database")
            print("Run 'py add_your_contacts.py' to add contacts")
        
        con.close()
        
    except Exception as e:
        print(f"Error: {e}")
        print("Database file 'jarvis.db' not found or corrupted")

if __name__ == "__main__":
    view_contacts()