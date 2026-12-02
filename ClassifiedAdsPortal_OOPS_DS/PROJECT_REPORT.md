# PROJECT REPORT: CLASSIFIED ADS PORTAL

## Abstract
The Classified Ads Portal is a web application for publishing, browsing and searching advertisements. HTML, CSS and JavaScript provide the interface, Flask handles server-side requests and MySQL stores data. OOPS classes organize advertisers, categories, ads and search behavior. A custom hash table indexes advertisements by ID.

## Problem statement
Classified listings can be scattered across different channels. This portal organizes listings in one place and lets visitors search by keyword and category.

## Objectives
- Create and browse classified advertisements.
- Store users, categories and ads in MySQL.
- Demonstrate OOPS classes, encapsulation and object relationships.
- Implement a hash table with collision handling.
- Use the hash table for advertisement ID lookup.

## Technologies
HTML5, CSS3, JavaScript, Python, Flask, MySQL, mysql-connector-python and python-dotenv.

## OOPS design
- Advertiser: advertiser ID, name, email; `display_details()`.
- Category: category ID and name; `display()`.
- Ad: ad fields, advertiser object; `display_summary()` and `matches_keyword()`.
- Search: searches Ad objects by keyword and category.
An Ad has an Advertiser object, demonstrating a has-a relationship. Classes encapsulate related data and behavior.

## Data Structures: Hash Table
The key is advertisement ID and the value is an Ad object. The hash function is `hash(key) % capacity`. Separate chaining stores colliding key-value pairs in a list at the same bucket.
Operations: insert, search, delete, display and clear.
Average expected insert/search/delete: O(1). Worst case: O(n), when many keys map to one bucket.

## Database
- users(user_id PK, name, email, password_hash, role, created_at)
- categories(category_id PK, name)
- advertisements(ad_id PK, advertiser_id FK, category_id FK, title, description, price, location, contact, image_url, created_at)
One user can publish many ads; one category can contain many ads.

## Modules
Authentication, advertisement management, search/filter, category listing, hash indexing and admin management.

## Test cases
1. Register valid user — account created.
2. Duplicate email — validation warning.
3. Valid login — session starts.
4. Invalid login — error shown.
5. Search keyword/category — matching ads shown.
6. Publish ad — stored in MySQL.
7. Open ad — hash lookup attempted, database fallback available.
8. Delete own ad — record removed.
9. Hash table insert/search/delete — correct value returned and removed.
10. Hash collision — colliding keys remain retrievable through chaining.

## Conclusion and future scope
The project combines OOPS and Data Structures in a practical web application. Future work can add image uploads, edit listings, pagination, favorites, buyer-seller messaging, analytics and production security hardening.
