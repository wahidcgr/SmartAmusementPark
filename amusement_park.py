
import sqlite3
from datetime import datetime

DB = "park.db"

RIDES = {
    "Roller Coaster": {"min_age": 12, "min_height": 140, "price": 300},
    "Drop Tower": {"min_age": 15, "min_height": 150, "price": 250},
    "Bumper Cars": {"min_age": 8, "min_height": 120, "price": 150},
    "Giant Wheel": {"min_age": 5, "min_height": 100, "price": 100},
    "Pirate Ship": {"min_age": 10, "min_height": 130, "price": 200}
}

def connect():
    return sqlite3.connect(DB)

def initialize():
    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS visitors(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        age INTEGER,
        height INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS employees(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        role TEXT,
        salary REAL
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS tickets(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        visitor_name TEXT,
        ride_name TEXT,
        amount REAL,
        booked_at TEXT
    )
    """)

    conn.commit()
    conn.close()

def eligible_rides(age, height):
    allowed = []
    for ride, rules in RIDES.items():
        if age >= rules["min_age"] and height >= rules["min_height"]:
            allowed.append(ride)
    return allowed

def add_visitor():
    name = input("Name: ")
    age = int(input("Age: "))
    height = int(input("Height(cm): "))

    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO visitors(name,age,height) VALUES(?,?,?)",
        (name, age, height)
    )
    conn.commit()
    conn.close()

    rides = eligible_rides(age, height)

    print("\nEligible Rides")
    for r in rides:
        print("-", r)

def view_visitors():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM visitors")
    rows = cur.fetchall()
    conn.close()

    print("\n=== VISITORS ===")
    for row in rows:
        print(row)

def search_visitor():
    name = input("Visitor Name: ")

    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "SELECT * FROM visitors WHERE name LIKE ?",
        ('%' + name + '%',)
    )
    rows = cur.fetchall()
    conn.close()

    for row in rows:
        print(row)

def delete_visitor():
    vid = input("Visitor ID: ")

    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM visitors WHERE id=?", (vid,))
    conn.commit()
    conn.close()

    print("Visitor deleted")

def add_employee():
    name = input("Employee Name: ")
    role = input("Role: ")
    salary = float(input("Salary: "))

    conn = connect()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO employees(name,role,salary) VALUES(?,?,?)",
        (name, role, salary)
    )

    conn.commit()
    conn.close()

def view_employees():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employees")
    rows = cur.fetchall()
    conn.close()

    for row in rows:
        print(row)

def book_ticket():
    visitor = input("Visitor Name: ")

    print("\nAvailable Rides")
    ride_names = list(RIDES.keys())

    for i, ride in enumerate(ride_names, start=1):
        print(f"{i}. {ride} - Rs.{RIDES[ride]['price']}")

    choice = int(input("Ride Number: "))

    ride = ride_names[choice - 1]
    amount = RIDES[ride]["price"]

    conn = connect()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO tickets(visitor_name,ride_name,amount,booked_at)
    VALUES(?,?,?,?)
    """, (
        visitor,
        ride,
        amount,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

    print(f"Ticket booked for {ride}")
    print(f"Amount: Rs.{amount}")

def view_tickets():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tickets")
    rows = cur.fetchall()
    conn.close()

    for row in rows:
        print(row)

def analytics():
    conn = connect()
    cur = conn.cursor()

    cur.execute("SELECT COUNT(*) FROM visitors")
    visitors = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM employees")
    employees = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM tickets")
    tickets = cur.fetchone()[0]

    cur.execute("SELECT COALESCE(SUM(amount),0) FROM tickets")
    revenue = cur.fetchone()[0]

    conn.close()

    print("\n=== ANALYTICS DASHBOARD ===")
    print("Total Visitors :", visitors)
    print("Total Employees:", employees)
    print("Tickets Sold   :", tickets)
    print("Revenue (Rs.)  :", revenue)

def admin_login():
    print("=== ADMIN LOGIN ===")

    username = input("Username: ")
    password = input("Password: ")

    return username == "admin" and password == "admin123"

def menu():
    while True:

        print("\n===== SMART AMUSEMENT PARK =====")
        print("1. Add Visitor")
        print("2. View Visitors")
        print("3. Search Visitor")
        print("4. Delete Visitor")
        print("5. Add Employee")
        print("6. View Employees")
        print("7. Book Ticket")
        print("8. View Tickets")
        print("9. Analytics Dashboard")
        print("10. Exit")

        choice = input("Choice: ")

        if choice == "1":
            add_visitor()

        elif choice == "2":
            view_visitors()

        elif choice == "3":
            search_visitor()

        elif choice == "4":
            delete_visitor()

        elif choice == "5":
            add_employee()

        elif choice == "6":
            view_employees()

        elif choice == "7":
            book_ticket()

        elif choice == "8":
            view_tickets()

        elif choice == "9":
            analytics()

        elif choice == "10":
            break

        else:
            print("Invalid choice")

initialize()

if admin_login():
    menu()
else:
    print("Access Denied")
