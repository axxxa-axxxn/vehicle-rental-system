# 🚗 Vehicle Rental System

A **Python Object-Oriented Programming (OOP)** project that simulates a vehicle rental service where customers can rent and return cars or bikes. This project demonstrates clean architecture, inheritance, encapsulation, and Python magic methods while following a modular folder structure.

---

## 📌 Features

* 🚗 Rent Cars
* 🏍 Rent Bikes
* 👤 Manage Customers
* 📋 View Available Vehicles
* 📄 View All Vehicles
* 💰 Calculate Rental Cost
* 🔄 Return Vehicles
* 🧾 Generate Rental Receipts
* 📚 View Rental History
* ✅ Prevent Double Booking

---

## 📂 Project Structure

```text
VehicleRentalSystem/
│
├── main.py
├── README.md
├── requirements.txt
│
├── models/
│   ├── __init__.py
│   ├── vehicle.py
│   ├── car.py
│   ├── bike.py
│   ├── customer.py
│   └── rental.py
│
├── services/
│   ├── __init__.py
│   └── rental_service.py
│
└── data/
    ├── __init__.py
    └── sample_data.py
```

---

## 🏗 Class Diagram

```text
                 Vehicle
         -----------------------
         vehicle_id
         brand
         model
         rent_per_day
         available
         -----------------------
         rent()
         return_vehicle()
         calculate_cost()
                ▲
        ┌───────┴────────┐
        │                │
      Car              Bike

Customer
   │
   │ rents
   ▼
Rental
```

---

## 🛠 Technologies Used

* Python 3
* Object-Oriented Programming (OOP)
* Python Standard Library
* Git & GitHub

---

## 🎯 OOP Concepts Demonstrated

### Encapsulation

* Private attributes using `_attribute`
* Access through `@property`

### Inheritance

* `Car` inherits from `Vehicle`
* `Bike` inherits from `Vehicle`

### Association

* `Rental` connects `Customer` and `Vehicle`

### Magic Methods

* `__init__()`
* `__str__()`
* `__repr__()`

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/axxxa-axxxn/Python_AI_4.git
```

### 2. Navigate to the project

```bash
cd VehicleRentalSystem
```

### 3. (Optional) Create a virtual environment

#### Using venv

```bash
python -m venv venv
```

Activate the environment:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

#### Using Conda

```bash
conda create -n vehicle-rental python=3.13
conda activate vehicle-rental
```

### 4. Run the project

```bash
python main.py
```

---

## 📷 Sample Menu

```text
==================================================
       VEHICLE RENTAL SYSTEM
==================================================

1. Show Available Vehicles
2. Show All Vehicles
3. Show Customers
4. Rent Vehicle
5. Return Vehicle
6. Show Rental History
7. Exit
```

---

## 🧾 Sample Receipt

```text
========== RENTAL RECEIPT ==========
Rental ID   : 1
Customer    : Ali
Vehicle     : Toyota Corolla
Days        : 5
Rent/Day    : Rs.3000
Total Cost  : Rs.15000
====================================
```

---

## 📖 Learning Outcomes

This project helped demonstrate:

* Object-Oriented Programming in Python
* Class Design
* Encapsulation
* Inheritance
* Object Relationships
* Modular Project Architecture
* Python Magic Methods
* Git & GitHub Workflow

---

## 👩‍💻 Author

**Ayela Ahsan**

---

## 📄 License

This project is created for educational and learning purposes.
