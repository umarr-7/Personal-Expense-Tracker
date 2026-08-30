# 💰 Personal Expense Tracker

A simple **Personal Expense Tracker** web application designed to help users record, view, and analyze their daily expenses.

The application allows users to enter expense details such as date, category, amount, and description. It also provides a category-wise summary and calculates the total amount spent.

---

## ✨ Features

### ➕ Add Expense

Users can add a new expense by entering:

* Date
* Expense category
* Amount in Indian Rupees (₹)
* Description

### 📋 View Expenses

All recorded expenses are displayed in a structured table containing:

* Date
* Category
* Amount
* Description

### 📊 Expense Summary

The application provides:

* Category-wise expense totals
* Overall total expenses
* A clear summary of spending

### 🗑️ Clear Expense Data

Users can clear all stored expense data through the **Exit (Clear Data)** option. A confirmation message is displayed before the data is deleted.

---

## 🛠️ Technologies Used

* **HTML & CSS** — Frontend structure and styling
* **Python** — Backend functionality
* **CSV** — Expense data storage
* **HTTP API** — Communication between the frontend and Python backend

---

## 📂 Project Structure

```text
Personal-Expense-Tracker/
│
├── html.css
└── expense_backend.py
```

### `html.css`

Contains the frontend structure and styling of the expense tracker, including:

* Page layout
* Forms
* Buttons
* Expense table
* Summary section
* Responsive styling

### `expense_backend.py`

Handles the backend functionality of the application, including:

* Adding expenses
* Retrieving expense records
* Calculating category-wise summaries
* Calculating total expenses
* Clearing expense data
* Providing API endpoints for the frontend

---

## ⚙️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repository-name.git
```

### 2. Navigate to the Project Folder

```bash
cd your-repository-name
```

### 3. Start the Python Backend

Run:

```bash
python expense_backend.py
```

The backend will start a local server.

### 4. Open the Application

Open the frontend in your browser using the local address provided by the backend/server setup.

---

## 📌 Expense Categories

The tracker can be used for different types of expenses, such as:

* 🍔 Food
* 🚗 Transport
* 🛍️ Shopping
* 💊 Medicine
* 🥛 Milk
* 📱 Recharge
* 📚 Stationery
* 🎉 Birthday
* ✈️ Trip
* 🏠 Necessities
* And more

Users can enter their own categories according to their requirements.

---

## 🎯 Project Objective

The objective of this project is to create a simple and practical application for managing personal expenses.

The project demonstrates the use of **frontend development, Python backend programming, API communication, and data management** to build a functional web-based application.

---

## 🔮 Future Improvements

Possible improvements for future versions include:

* 📈 Expense charts and graphs
* 🔍 Search and filtering
* ✏️ Edit existing expenses
* 🗑️ Delete individual expenses
* 📅 Monthly and yearly expense reports
* 💾 Database integration
* 📱 Improved mobile interface
* 🌙 Dark mode
* 📤 Export expenses to Excel or PDF
* 🔐 User authentication

---

## 👨‍💻 Author

**Mohd Umar Farooq Khan**

A personal project created for learning and implementing web development and Python backend concepts.

---

## 📄 License

This project is intended for **educational and personal use**.
