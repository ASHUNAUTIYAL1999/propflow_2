# PropFlow ERP

A production-grade Real Estate ERP & CRM system built using Django and Django REST Framework.

## Features
- Custom User & Role-Based Access
- CRM (Leads & Follow-ups)
- Sales Booking & Unit Management
- Installment-Based Payments & Invoices
- Management Dashboard
- REST APIs with JWT Authentication

## Tech Stack
- Python
- Django
- Django REST Framework
- JWT Authentication
- SQLite / PostgreSQL

## Setup
```bash
git clone <repo-url>
cd propflow
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
