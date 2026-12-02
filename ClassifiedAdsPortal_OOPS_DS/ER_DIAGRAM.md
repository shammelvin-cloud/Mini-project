# Diagrams

## Entity relationship diagram
```mermaid
erDiagram
 USERS ||--o{ ADVERTISEMENTS : publishes
 CATEGORIES ||--o{ ADVERTISEMENTS : classifies
 USERS { int user_id PK; varchar name; varchar email; varchar password_hash; enum role }
 CATEGORIES { int category_id PK; varchar name }
 ADVERTISEMENTS { int ad_id PK; int advertiser_id FK; int category_id FK; varchar title; text description; decimal price }
```

## Application flow
```mermaid
flowchart TD
 A[Visitor] --> B[Flask app]
 B --> C[Read ads from MySQL]
 C --> D[Create Ad objects]
 D --> E[Build HashTable index]
 E --> F[Search class filters ads]
 F --> G[Render HTML results]
 H[Open ad detail] --> I[HashTable search by ID]
 I --> J{Found?}
 J -- Yes --> K[Render details]
 J -- No --> L[Fetch from MySQL]
 L --> M[Insert into HashTable]
 M --> K
```
