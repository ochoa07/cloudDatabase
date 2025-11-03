import firebase_admin
from firebase_admin import credentials, firestore

# Initialize Firestore
cred = credentials.Certificate("serviceAccountKey.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# CREATE (Add new data)
def add_data():
    date = input("Enter date (YYYY-MM-DD): ")
    steps = int(input("Enter steps: "))
    calories = int(input("Enter calories burned: "))
    data = {"date": date, "steps": steps, "calories_burned": calories}
    db.collection("fitness_data").add(data)
    print("Data added successfully!\n")

# READ (View all data)
def read_data():
    print("\n All fitness records:")
    docs = db.collection("fitness_data").get()
    for doc in docs:
        print(f"{doc.id} => {doc.to_dict()}")
    print()

# UPDATE (Edit existing data)
def update_data():
    doc_id = input("Enter document ID to update: ")
    steps = int(input("Enter new step count: "))
    calories = int(input("Enter new calories burned: "))
    db.collection("fitness_data").document(doc_id).update({
        "steps": steps,
        "calories_burned": calories
    })
    print("Data updated successfully!\n")

# DELETE (Remove a document)
def delete_data():
    doc_id = input("Enter document ID to delete: ")
    db.collection("fitness_data").document(doc_id).delete()
    print("Document deleted successfully!\n")

# Menu loop
while True:
    print("=== Health & Fitness Tracker ===")
    print("1. Add Data")
    print("2. View Data")
    print("3. Update Data")
    print("4. Delete Data")
    print("5. Exit")
    choice = input("Choose an option: ")

    if choice == "1":
        add_data()
    elif choice == "2":
        read_data()
    elif choice == "3":
        update_data()
    elif choice == "4":
        delete_data()
    elif choice == "5":
        print("Goodbye!")
        break
    else:
        print("Invalid option. Try again.\n")