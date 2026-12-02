# Classified Ads Portal — OOPS + Data Structures

A beginner-level mini project using **HTML, CSS, JavaScript, Python Flask and MySQL**.

## Features
- Registration, login and logout; passwords are hashed.
- Browse advertisements; search by keyword and category.
- Post ads, view details, manage own ads and admin deletion.
- MySQL is permanent storage.
- A custom HashTable indexes ads by ID and is used by the ad-details route.

## OOPS classes
- `Advertiser`: user identity and display method.
- `Category`: category information.
- `Ad`: ad data, summary and keyword matching.
- `Search`: keyword/category filtering of Ad objects.
- `Ad` contains an `Advertiser` object, demonstrating a has-a relationship.

## Data Structures
`hash_table.py` implements insert, search, delete and display using modulo hashing and separate chaining.
Average expected insert/search/delete: O(1). Worst case: O(n) if many keys collide.

## Setup in VS Code
1. Install Python 3.10+ and MySQL Server.
2. Open `database.sql` in MySQL Workbench and execute it.
3. Extract this ZIP and open the extracted folder in VS Code.
4. Create a virtual environment:
   - Windows: `py -m venv venv` then `venv\\Scripts\\activate`
   - macOS/Linux: `python3 -m venv venv` then `source venv/bin/activate`
5. Install packages: `pip install -r requirements.txt`
6. Copy `.env.example` to `.env` and enter your MySQL password/settings.
7. Run `python app.py` and visit http://127.0.0.1:5000
8. Register, log in and publish a test ad.

To enable admin for your account, run in MySQL:
`UPDATE users SET role='admin' WHERE email='your-email@example.com';`
Then log out and log in again.

## Subject demonstrations
Run `python demo_oops.py` and `python demo_hash_table.py`.

## Files
- `PROJECT_REPORT.md`: abstract, objectives, OOPS design, hash table explanation, complexity and test cases.
- `ER_DIAGRAM.md`: database ER and application flow diagrams.
- `templates/`, `static/`: frontend pages and styling.

Academic starter only. Before public deployment, add CSRF protection, stricter validation, rate limiting, HTTPS and secure production settings.
