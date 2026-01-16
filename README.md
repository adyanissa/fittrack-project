# Gym Management System (Flask REST API)

A **Gym Management System** built with **Flask**, **SQLAlchemy**, and **Pydantic**.  
This system centralizes gym operations such as **members management**, **subscriptions**, **payments**, **check-ins**, **class scheduling/enrollment (including waitlists)**, and **workout plans**.

---

## Table of Contents
- [Project Overview](#project-overview)
- [Problem Statement](#problem-statement)
- [Solution](#solution)
- [System Usage Guide (For Users)](#system-usage-guide-for-users)
  - [Admins](#admins)
  - [Reception / Front Desk](#reception--front-desk)
  - [Trainers](#trainers)
- [API Endpoints Overview](#api-endpoints-overview)
- [Architecture](#architecture)
- [OOP Concepts Used](#oop-concepts-used)
- [Technologies](#technologies)
- [How to Run](#how-to-run)

---

## Project Overview

This project provides a complete backend **REST API** for managing a gym.  
It supports the full workflow of gym operations:

- Member registration and activation  
- Subscription and plan assignment (monthly / punch-card / packages)  
- Payments management (pending / paid / cancelled)  
- Automatic check-in approval/rejection based on subscription rules  
- Class scheduling + enrollment + participants/waitlist  
- Workout plans created by trainers for members  

---

## Problem Statement

Gyms often rely on spreadsheets or disconnected tools, which causes:

- Unclear subscription status (active / frozen / expired / debt)  
- Manual and error-prone check-in verification  
- Poor tracking of member attendance  
- Unorganized class enrollment and waitlists  
- No structured tracking for trainer workout plans  

---

## Solution

This system solves the problem by providing one centralized API with clear business rules:

- Members can Check-in only if they have an **active subscription**
- Subscriptions support **freeze / unfreeze**
- Payments affect subscription health (e.g., debt handling)
- Class sessions manage capacity and enrollment/waitlists
- Trainers can create and maintain structured workout plans for members

---

## System Usage Guide (For Users)

### Admins
Admins can manage:
- Members, trainers, plans, subscriptions, payments, classes, workouts
- Other admins (roles, password change)

### Reception / Front Desk
Front desk staff can:
- Register and activate members
- Assign subscriptions
- Check subscription status
- Perform member check-ins

### Trainers
Trainers can:
- View their classes
- Create workout plans for members
- Manage and deactivate plans

---

## API Endpoints Overview

> All endpoints are prefixed with `/api`

Examples:
- `POST /api/members` → create member  
- `POST /api/members/{id}/subscriptions` → assign subscription  
- `POST /api/members/{id}/checkin` → member check-in  
- `POST /api/classes/{id}/enroll` → enroll member in class  
- `POST /api/workout-plans` → create workout plan  

---

## Architecture

This project follows a **Layered Architecture** (Separation of Concerns):

1. **API Layer (Flask Blueprints)**
   - Handles requests and responses  
   - Parses input  
   - Calls services  

2. **Schemas Layer (Pydantic)**
   - Validates request payloads  
   - Ensures correct types and required fields  

3. **Services Layer**
   - Contains business logic  
   - Implements rules for:
     - subscription eligibility  
     - check-in approval/rejection  
     - enrollment and waitlist behavior  
     - payment status changes  

4. **Repositories Layer**
   - Handles database operations  
   - Querying and persistence logic  

5. **Models Layer (SQLAlchemy ORM)**
   - Database entities + relationships  

---

## OOP Concepts Used

### Inheritance
A base class `Person` is used to avoid repeating common fields:
- `Person` → base class  
- `Member(Person)`  
- `Trainer(Person)`  

### Polymorphism (SQLAlchemy Polymorphic Mapping)
`Person` includes a `type` discriminator column:
- If `type="member"` → SQLAlchemy returns a `Member` object  
- If `type="trainer"` → SQLAlchemy returns a `Trainer` object  

###  Encapsulation
Many model fields are private (`_status`, `_amount`, `_price`) and accessed using:
- `@property` getters and setters  

This ensures validation rules such as:
- preventing negative values  
- limiting allowed status values  
- trimming/formatting strings  

---

## Technologies
- **Python**
- **Flask**
- **SQLAlchemy**
- **Pydantic**
- **REST API**
- **SQLite / PostgreSQL** (depending on configuration)

---

## How to Run

DB_USER = os.environ.get('DB_USER', 'root')
DB_PASSWORD = os.environ.get('DB_PASSWORD', 'admin1234!')
DB_HOST = os.environ.get('DB_HOST', 'localhost')
DB_NAME = os.environ.get('DB_NAME', 'fittrack')

SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}?charset=utf8mb4'