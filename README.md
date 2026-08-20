# 🏠 PropertyPilot

**PropertyPilot** is a Python-based console application designed to manage property information efficiently. It provides a simple menu-driven interface for performing property management operations using a modular software architecture and SQLite database.

## 📌 Project Overview

PropertyPilot allows users to manage property records through a console-based application.

The application follows a layered structure with separate modules for:

* Property model
* Data access
* Business/service logic
* Interfaces
* Utility and input validation
* Application entry point

The project uses **SQLite** for persistent data storage.

## ✨ Features

* Add new property
* View property details
* Search properties
* Update property information
* Delete property records
* Property ID validation
* Input validation
* SQLite database integration
* Menu-driven console interface
* Modular and maintainable project structure

## 🛠️ Technologies Used

* **Programming Language:** Python
* **Database:** SQLite
* **Development Environment:** Visual Studio Code
* **Version Control:** Git & GitHub

## 📂 Project Structure

```text
PropertyPilot/
│
├── dao/
│   ├── __init__.py
│   └── property_dao.py
│
├── interfaces/
│   ├── __init__.py
│   └── property_interface.py
│
├── model/
│   ├── __init__.py
│   └── property.py
│
├── service/
│   ├── __init__.py
│   └── property_service.py
│
├── util/
│   ├── __init__.py
│   └── input_util.py
│
├── main.py
├── .gitignore
└── README.md
```

## 🏗️ Architecture

The project is organized into different layers:

### Model

The `model` package contains the property-related data structure.

### DAO

The `dao` package handles database-related operations such as storing, retrieving, updating, and deleting property records.

### Service

The `service` package contains the application's business logic and connects the user operations with the data access layer.

### Interface

The `interfaces` package defines the operations that can be performed by the application.

### Utility

The `util` package contains reusable functions for handling user input and validation.

### Main

`main.py` is the entry point of the application. It provides the console menu and coordinates the different components.

## 🗄️ Database

PropertyPilot uses **SQLite** to store property information.

The database provides persistent storage so that property records can be maintained between program executions.

The database file is generated locally and is excluded from GitHub using `.gitignore`.

## 🧩 OOP Concepts Used

The project demonstrates important Object-Oriented Programming concepts, including:

* Classes and Objects
* Encapsulation
* Abstraction
* Inheritance
* Polymorphism
* Interfaces
* Constructors
* Method Overriding

These concepts help make the application modular, reusable, and easier to maintain.

## ▶️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/vyshnavidumpala/PropertyPilot.git
```

### 2. Open the project

```bash
cd PropertyPilot
```

### 3. Run the application

```bash
python main.py
```

The application will start in the console and display the available property management operations.

## 💻 Application Operations

The application provides a menu-driven interface where the user can perform operations such as:

```text
1. Add Property
2. View Properties
3. Search Property
4. Update Property
5. Delete Property
6. Exit
```

## 🚀 Future Enhancements

Possible future improvements include:

* Graphical user interface
* Web-based property management
* Property image support
* Advanced property search and filtering
* User authentication
* Location/map integration
* Property recommendation system
* Cloud database integration

## 👩‍💻 Author

**Vyshnavi Dumpala**

B.Tech – Computer Science and Engineering (AI & ML)

## 📜 License

This project is created for educational and academic purposes.
