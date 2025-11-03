# Health & Fitness Tracker

This project is a simple **Python-based Health and Fitness Tracker** that connects to a **Firestore (Firebase) cloud database**.  
It demonstrates how to perform all five CRUD operations — **Create, Read, Update, and Delete** — in a cloud environment using the `firebase-admin` library.  
The goal of this project is to show how a local program can communicate with a cloud database to store and manage fitness data like steps, calories, and dates.


## Instructions for Build and Use

Steps to build and/or run the software:

1. Install Python on your computer.
2. Install the Firebase Admin library using pip install firebase-admin.
3. Create a Firebase project, download the service account key, and save it in the same folder as your Python file.
4. Run the program in VS Code or your terminal using python main.py.

Instructions for using the software:

1. Choose an option from the menu (Add, View, Update, or Delete data).
2. Enter the requested information (like date, steps, and calories).
3. Check your Firestore database to see the changes appear.

## Development Environment 

To recreate the development environment, you need the following software and/or libraries with the specified versions:

* Python 3.10 or higher
* Firebase Admin SDK (firebase-admin)
* VS Code (or any Python IDE)

## Useful Websites to Learn More

I found these websites useful in developing this software:

* [Firestore Documentation](https://firebase.google.com/docs/firestore)
* [Tech With Tim – Firebase with Python Tutorial](https://www.youtube.com/watch?v=4E0cQmYL3aI)
* [NoSQL Tutorial – Guru99](https://www.guru99.com/nosql-tutorial.html)

## Future Work

The following items I plan to fix, improve, and/or add to this project in the future:

* [ ] Add user login and authentication.
* [ ] Add more fitness metrics (like sleep hours or heart rate).
* [ ] Create a simple web or GUI interface to make it more user-friendly.