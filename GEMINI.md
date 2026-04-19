# Project: Cloud-Ready Expense Tracker

## Overview
A Python-based application to track monthly expenses, categorize spending, and generate financial summaries. The app is designed to be developed locally and easily deployed to Google Cloud Platform (GCP).

## Categories to Implement
The application must support the following spending categories:
- **Food:** Dining out, snacks, coffee.
- **Rent:** Monthly housing payments.
- **Entertainment:** Movies, concerts, hobbies (Diversion).
- **Personal Items:** Clothes, hygiene, gadgets.
- **Fuel:** Gasoline and transportation costs.
- **Groceries:** Supermarket and household essentials.
- **Subscriptions:** Streaming services, software, gym.
- **Utilities:** Water, electricity, internet (Recibos).

## Feature Requirements
1. **Expense Logging:** Input fields for Item Name, Amount, Date, and Category.
2. **Persistence:** Use an abstraction layer (SQLAlchemy) to store data.
3. **Monthly Reporting:** A function to aggregate total spending and provide a per-category breakdown.
4. **Cloud Compatibility:** Include a `Dockerfile` and a `requirements.txt` for containerization.
5. **Very cool, epic and interactive UI: ** The UI has to be very easy for the end user, but it has to also be very awesome and interactive as well, it has to be responsive because most of the time will be access from a phone.

## Technical Stack
- **Language:** Python 
- **Framework:** FastAPI
- **Database:** SQLite (Local) / Google Cloud SQL (Production).
- **Deployment Target:** Google Cloud Run.
