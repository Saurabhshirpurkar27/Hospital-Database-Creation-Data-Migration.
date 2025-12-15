# 🏥 Hospital Database Creation & Data Migration

![MySQL](https://img.shields.io/badge/Database-MySQL-blue)
![SQL](https://img.shields.io/badge/Language-SQL-orange)
![Python](https://img.shields.io/badge/Python-3.x-yellow)
![Flask](https://img.shields.io/badge/Framework-Flask-black)
![Status](https://img.shields.io/badge/Project-Completed-brightgreen)

## 📌 Problem Statement: Hospital Database Migration & Automation

---

## 📖 Background

Our hospital has been maintaining all operational records — including **patients, doctors, appointments, prescriptions, lab reports, and billing** — using Excel files. As hospital operations scaled, this approach became:

* ❌ Error-prone
* ❌ Difficult to manage relationships
* ❌ Inefficient for reporting
* ❌ Risky for data integrity and security

To overcome these limitations, we transitioned to a **relational database system** that ensures **data accuracy, integrity, scalability, and automation**.

---

## 🎯 Project Objective

The objective of this project is to:

* Design a **robust relational database** for hospital operations
* Migrate existing **Excel-based data** into structured tables
* Enforce **business rules and data validations**
* Enable **secure access control** for doctors
* Generate **department-wise revenue reports**

---

## 🗄️ Database Design Overview

### 📐 ER Diagram Description

The Entity-Relationship (ER) Diagram represents the logical structure of the Hospital Database and defines how different entities interact with each other.

<h2 align="center">📐 ER Diagram</h2>

<p align="center">
  <img src="flow_daigram.svg" width="900">
</p>

#### 🔹 Entities & Relationships

* **Departments**

  * Each department has a unique `departmentID`
  * One department can have **multiple doctors** (1:N)

* **Doctors**

  * Each doctor belongs to **one department**
  * A doctor can attend **multiple appointments**

* **Patients**

  * Each patient has a unique patient ID
  * A patient can book **multiple appointments**

* **Appointments**

  * Acts as a **bridge entity** between Doctors and Patients
  * Ensures valid scheduling using foreign keys

* **Prescriptions**

  * Each prescription is linked to **one appointment**

* **Lab Reports**

  * Each lab report is generated per appointment

* **Billing**

  * Each bill is associated with a single appointment
  * Used for revenue and financial reporting

#### 🔗 Relationship Summary

* Departments → Doctors (1:N)
* Doctors → Appointments (1:N)
* Patients → Appointments (1:N)
* Appointments → Prescriptions (1:N)
* Appointments → Lab Reports (1:N)
* Appointments → Billing (1:1)

> This ER design ensures **data normalization**, **referential integrity**, and **scalability**.

---

## 🗄️ Database Design Overview

The database is designed using **MySQL** and follows normalization principles.

### Core Tables

* `departments`
* `doctors`
* `patients`
* `appointments`
* `prescriptions`
* `labreports`
* `bill`

Each table uses **primary keys**, **foreign keys**, and **constraints** to maintain integrity.

---

## 🧩 Problems Solved by the Database Design

---

### 1️⃣ Lack of Unique Identifiers

**Problem:**

* Excel data had no guaranteed unique IDs for patients, doctors, departments, or appointments.

**Solution:**

* Introduced **AUTO_INCREMENT primary keys** for all core entities.
* Ensured every record has a **unique identifier**.

---

### 2️⃣ Disconnected Relationships

**Problem:**

* Appointments in Excel were not linked to valid patients or doctors.

**Solution:**

* Implemented **foreign key constraints**:

  * Appointments → Patients
  * Appointments → Doctors
  * Doctors → Departments
* This enforces **referential integrity** and prevents orphan records.

---

### 3️⃣ Invalid or Ambiguous Data Entries

**Problem:**

* Invalid gender values (`X`)
* Incorrect appointment statuses (`On Hold`)
* Inconsistent date formats

**Solution:**

* Applied **CHECK constraints**:

```sql
Gender IN ('M', 'F', 'O')
Status IN ('Scheduled', 'Completed', 'Cancelled')
```

* Standardized date and datetime formats

---

### 4️⃣ Unregulated Scheduling

**Problem:**

* Doctors were double-booked
* Appointments were scheduled in the past

**Solution:**

* Enforced business rules:

  * Appointment time must be **future datetime**
  * One doctor cannot have overlapping appointments
* Validation handled using **constraints and logic during insertion**

---

### 5️⃣ Open Access to Sensitive Patient Information

**Problem:**

* All doctors could view all patient data, regardless of role or department.

**Solution:**

* Implemented **role-based access logic**:

| Role          | Access Level                                                  |
| ------------- | ------------------------------------------------------------- |
| Senior Doctor | All patients in their department                              |
| Junior Doctor | Only assigned patients (appointments, prescriptions, reports) |

* Access is controlled at the **application/query level**

---

### 6️⃣ Disconnected Reporting

**Problem:**

* No way to generate hospital-wide or department-wise billing reports.

**Solution:**

* Designed billing table linked to appointments
* Created **monthly department-wise revenue reports** using SQL aggregation

Example:

```sql
SELECT d.name AS department, SUM(b.amount) AS monthly_revenue
FROM bill b
JOIN appointments a ON b.appoinmentID = a.appoinmentID
JOIN doctors doc ON a.doctorID = doc.doctorID
JOIN departments d ON doc.departmentID = d.departmentID
GROUP BY d.name;
```

---

## 🔄 Data Migration Process

1. Imported Excel data into a **staging table (`hospital_data`)**
2. Cleaned data:

   * Removed empty strings
   * Converted invalid values to NULL
3. Inserted data into normalized tables
4. Maintained **data integrity during migration**

---

## 📸 Screenshots (Optional)

> Screenshots can be added here to show:

* Database tables
* Sample SELECT queries
* Revenue report output
* Flask UI (if implemented)

```text
/screenshots
 ├── tables.png
 ├── doctors_list.png
 ├── revenue_report.png
```

---

## 🛠️ Technologies Used

* **MySQL** – Database design & queries
* **SQL** – Constraints, joins, reports
* **Flask (optional extension)** – Application layer
* **VS Code** – Development environment
* **Excel / CSV** – Source data

---

## ▶️ How to Run This Project

Follow these steps to run the Hospital Database project locally:

### 1️⃣ Prerequisites

* MySQL Server (8.x recommended)
* MySQL Workbench / CLI
* Python 3.8+ (optional, for Flask extension)
* VS Code (recommended)

---

### 2️⃣ Database Setup

1. Create database:

```sql
CREATE DATABASE `shushruta`;
USE `shushruta`;
```

2. Run the provided SQL schema file to create tables:

* departments
* doctors
* patients
* appointments
* prescriptions
* labreports
* bill

---

### 3️⃣ Data Migration

1. Import Excel/CSV data into a staging table (`hospital_data`)
2. Clean data:

   * Remove empty strings
   * Convert invalid values to NULL
3. Insert data into normalized tables using INSERT…SELECT queries

---

### 4️⃣ Verify Data

```sql
SELECT * FROM doctors LIMIT 10;
SELECT * FROM patients LIMIT 10;
SELECT * FROM appointments LIMIT 10;
```

---

### 5️⃣ (Optional) Run Flask Application

```bash
pip install flask mysql-connector-python
python app.py
```

Access the app at:

```
http://127.0.0.1:5000
```

---

## 📊 Key Outcomes

* ✅ Structured & normalized hospital database
* ✅ Clean migration from Excel to MySQL
* ✅ Enforced business rules & validations
* ✅ Secure, role-based data access
* ✅ Automated department-wise revenue reporting

---

## 🚀 Future Enhancements

* Web-based UI using Flask
* Authentication & authorization
* Audit logs
* Dashboard with KPIs

---

## 👨‍💻 Author

**Saurabh Shirpurkar**
Data Analyst | SQL | Python | Power BI

---

⭐ *If you found this project helpful, feel free to star the repository!*
