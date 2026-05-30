# 📚 Flask Book Management System

A simple Book Management Web Application built with Python, Flask, and MongoDB.

This project allows users to manage books through a web interface with features such as:

- Add new books
- View all books
- Find books by ISBN
- Update book information
- Delete books
- MongoDB database integration
- ISBN uniqueness validation
- Error handling for invalid operations

---

# 🚀 Technologies Used

- Python
- Flask
- MongoDB
- PyMongo
- HTML Templates

---

# 📁 Project Structure

```text
project/
│
├── App.py
├── Book_Class.py
├── Model.py
├── templates/
├── static/
│
├── requirements.txt
└── README.md
```

---

# ⚙️ How the Project Works

The application follows a simple layered architecture:

## 1. Flask Application Layer (`App.py`)

Handles:

- Web routes
- HTTP requests
- Rendering HTML pages
- Form processing
- Redirects
- Session management

Main routes:

| Route        | Description             |
| ------------ | ----------------------- |
| `/`          | Home page               |
| `/about`     | About page              |
| `/newbook`   | Add a new book          |
| `/bookslist` | Show all books          |
| `/find`      | Find a book by ISBN     |
| `/update`    | Update book information |
| `/delete`    | Delete a book           |

---

## 2. Business Logic Layer (`Book_Class.py`)

Contains the `Book` class and handles:

- Book object creation
- Data validation
- Custom exceptions
- Communication with the database layer

Custom Exceptions:

- `ISBN_UNIQUE_ERROR`
- `BOOK_NOT_FOUND`

---

## 3. Database Layer (`Model.py`)

Handles all MongoDB operations:

- Insert books
- Find books
- Update books
- Delete books
- Retrieve all books

MongoDB connection:

```python
pymongo.MongoClient('mongodb://127.0.0.1:27017')
```

Database name:

```text
books
```

Collection name:

```text
books_collection
```

---

# ✅ Features

## Add Books

Users can add books with:

- ISBN
- Title
- Author
- Price
- Pages

The system prevents duplicate ISBN values.

---

## Find Books

Users can search for a book using its ISBN.

---

## Update Books

Users can edit existing book information.

The application also validates ISBN uniqueness during updates.

---

## Delete Books

Books can be removed using their ISBN.

---

## Error Handling

The application handles common errors such as:

- Duplicate ISBN
- Non-existent book ISBN

and displays friendly error pages.

---

# 🛠️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/AliAbutorabi/Advanced-Python-Technical-and-Vocational-final-Prj.git
```

---

## 2. Open Project Folder

```bash
cd Advanced-Python-Technical-and-Vocational-final-Prj
```

---

## 3. Create Virtual Environment (Recommended)

### Windows

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 4. Install Required Packages

```bash
pip install flask pymongo
```

or

```bash
pip install -r requirements.txt
```

---

# 🗄️ MongoDB Setup

Make sure MongoDB is installed and running locally.

Default MongoDB address used in this project:

```text
mongodb://127.0.0.1:27017
```

You can start MongoDB locally before running the project.

---

# ▶️ Run the Application

Run:

```bash
python App.py
```

Flask will start in debug mode.

Open your browser and go to:

```text
http://127.0.0.1:5000
```

---

# 📌 Notes

- This project uses Flask sessions during the update process.
- MongoDB must be running before starting the application.
- ISBN values must be unique.
- The application currently uses local MongoDB storage.

---

# 📖 Future Improvements

Possible future upgrades:

- User authentication
- Better UI design
- REST API support
- ISBN format validation
- Docker support
- Search by title or author
- Pagination
- Unit testing

---

# 👨‍💻 Author

Developed by Ali Abutorabi
