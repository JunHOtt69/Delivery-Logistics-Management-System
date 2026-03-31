# 🚚 Delivery & Logistics Management System

A Python-based console application that simulates a full delivery ecosystem — from placing an order to completing a delivery. The system supports three user roles: **Customer**, **Driver**, and **Admin**, each with their own dashboard and features.

---

## 👥 Team Members

| Name | Student ID |
|---|---|
| Lim Jun Hong | TP081581 |
| Lee Zhen Sheng | TP080618 |
| Mok Yu Sheng | TP080029 |

> Module: Programming with Python (092024-MAL)  
> Intake: UCDF2405ICT (SE)

---

## ✨ Features

### 🔐 Authentication
- Register as Customer, Driver, or Admin (Admin requires invite code)
- Login with username & password
- Forgot password recovery via favourite colour
- Edit profile (username, email, password, favourite colour)

### 🙋 Customer Dashboard
- **Order Management** — place new orders, pay for existing orders
- **Create Order** — select pickup & delivery address, input parcel weight; delivery fee auto-calculated based on distance and weight
- **Payment Management** — add/remove payment methods (Credit Card, Debit Card, DuitNow)

### 🚗 Driver Dashboard
- **View Delivery Details** — tabular view of assigned deliveries and vehicle performance metrics
- **Update Driver Status** — start journey, update current location with timestamp, log fuel consumption & cost, report vehicle problems

### 🛠️ Admin Dashboard
- **Vehicle Management** — add/remove vehicles, view vehicle details, view maintenance history, plan vehicle inspections
- **Driver Management** — view driver status, location, and assigned vehicle
- **Fuel Management** — track average fuel consumption per vehicle
- **View Reports** — auto-calculated delivery and performance reports
- **View Deliveries & Assign Orders** — view all deliveries and assign orders to drivers
- **Manage Invite Code** — control admin registration access

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x — download from [python.org](https://python.org)
- VS Code (recommended) with the **Python extension** by Microsoft

## ⚠️ Project Constraints

- This project was developed using **Python built-in functions only**
- The use of external libraries (e.g. `pip install`) is **strictly not allowed** as per assignment requirements

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   ```

2. **Open the project folder in VS Code**
   - Go to **File > Open Folder**
   - Select the cloned project folder (make sure the `.py` file and all `.txt` files are in the **same folder**)

3. **Enable running in terminal (important for input prompts)**
   - Go to **File > Preferences > Settings** (`Ctrl+,`)
   - Search `Code Runner: Run in Terminal`
   - ✅ Check the box to enable it

4. **Run the program**
   - Open `Main Body Group Assignment 2.6.py`
   - Press `F6` or click the **▶ Run** button
   - The terminal will open and you can interact with the program

---

## 📁 Project Structure

```
project-folder/
├── Main Body Group Assignment 2.6.py   # Main program
├── user_info.txt                        # User account data
├── orders_info.txt                      # Orders data
├── delivery.txt                         # Delivery records
├── payment_info.txt                     # Payment methods data
├── driver_info.txt                      # Driver profiles
├── driver_management.txt                # Driver status & location
├── vehicle_info.txt                     # Vehicle details
├── vehicle_fuel_consumption.txt         # Fuel logs
├── maintenance_schedule.txt             # Maintenance records
├── fuel_management.txt                  # Fuel management data
├── turnaround_time.txt                  # Delivery turnaround data
└── invite_code.txt                      # Admin invite codes
```

> ⚠️ **Important:** All `.txt` files must be in the **same folder** as the `.py` file, otherwise the program will throw a `FileNotFoundError`.

---

## 📄 License

This project is for educational purposes only.