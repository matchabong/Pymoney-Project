# Pymoney-Project
# Python Expense Tracker (CLI)

A command-line interface (CLI) application developed in Python to help users manage their personal finances. This tool allows for tracking income and expenses with support for nested categories, recursive searching, and data persistence.

## 📌 Features

* **Record Management**: Add, view, and delete financial records.
* **Nested Categories**: Supports a hierarchical category system (e.g., `expense` -> `food` -> `lunch`).
* **Smart Search (`find`)**: Recursively finds records. Searching for a parent category (like `food`) will automatically retrieve records from all its subcategories (like `breakfast`, `lunch`, etc.).
* **Data Persistence**: Automatically saves and loads your balance and transaction history using `records.txt`.
* **Error Handling**: Robust handling of invalid inputs and file errors.

## 🚀 Getting Started

### Prerequisites
* Python 3.6 installed on your system.

### How to Run
1.  Download the script file.
2.  Open your terminal or command prompt.
3.  Navigate to the directory containing the file.
4.  Run the following command:

```bash
python pymoney_hw.py
