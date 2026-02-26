# 📚 Student Contact Manager

A console-based Python program that allows school administrators to manage student, parent, and teacher contact details efficiently.

---

## 🚀 Features

- Add new contacts
- Update existing contacts
- Delete contacts
- Search for a contact
- List all contacts
- Prevent duplicate emails and phone numbers
- Input validation with friendly messages

---

## 🗂 Data Structures Used

### 1️⃣ Dictionary (Main Storage)

Contacts are stored in a dictionary where:

- The **key** is a unique identifier (Student ID or Email)
- The **value** is another dictionary containing contact details

Example structure:

```python
contacts = {
    "ST001": {
        "full_name": "John Doe",
        "email": "john@email.com",
        "phone": "08012345678",
        "role": "Student"
    }
}

---

### 2️⃣ Sets (Duplicate Prevention)

Two sets are used to prevent duplicate data:

emails = set()
phones = set()

Sets ensure:

No duplicate email addresses

No duplicate phone numbers

🛠 How to Run the Program

1. Make sure Python is installed.

2. Open terminal in the project folder.

3. Run:

python student_contact_manager.py

📌 Roles Supported

Student

Parent

Teacher

🎯 Learning Objectives

This project demonstrates:

Dictionaries and nested dictionaries

Sets for data validation

CRUD operations (Create, Read, Update, Delete)

Input validation

Loop-based menu systems

Function organization

👨‍💻 Author

Mustapha Usman Khalifa