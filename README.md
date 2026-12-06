
# Mini ERP - Inventory Management System

A beginner-friendly Inventory Management System developed
using Python, Flask, SQLite, HTML, and Bootstrap 5.

## Project Overview

Mini ERP helps small businesses manage their product
inventory, monitor stock levels, and estimate reorder
quantities through a simple dashboard.

## Features

- Add new products
- View product inventory
- Update product stock
- Delete products
- Low stock alerts
- Out of stock detection
- Inventory analytics
- Total inventory value calculation
- Smart reorder estimator

## Technologies Used

- Python
- Flask
- SQLite
- HTML5
- Bootstrap 5
- Jinja2
- Git and GitHub

## Project Structure

mini_erp/
│
├── app.py
├── database.py
├── insert_products.py
├── inventory.db
├── templates/
│   └── index.html
└── README.md

## Installation and Setup

1. Clone this repository.

2. Create a virtual environment:

   python -m venv venv

3. Activate it:

   Windows:
   venv\Scripts\Activate.ps1

4. Install Flask:

   pip install flask

5. Create the database:

   python database.py

6. Insert sample products:

   python insert_products.py

7. Run the application:

   python app.py

8. Open your browser:

   http://127.0.0.1:5000

## Author

Developed as a portfolio project to gain practical
experience in Python and web application development.
