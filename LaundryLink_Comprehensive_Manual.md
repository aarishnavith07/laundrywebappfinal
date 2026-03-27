# 🌊 LaundryLink - Comprehensive User & Admin Platform Manual

Welcome to the **LaundryLink** platform! This comprehensive manual details the platform's local execution, user behaviors, internal architecture, and database relational logic in a highly visual approach.

---

## 1️⃣ Startup Manual: How to Start the App

You possess a fully compiled standalone version of the platform. There are two primary ways to run LaundryLink securely on your machine:

### Method A: The Quick Desktop App (Recommended)
1. Navigate to your **Desktop**.
2. Locate the **`LaundryLink`** application icon (the blue washing machine logo).
3. **Double-click the icon** directly.
4. *Action Sequence:* The Flask backend server securely executes in a hidden window, and your native default web browser (Chrome, Edge, Safari) automatically launches pointing to the local dashboard at `http://localhost:8000`.

### Method B: Manual Terminal Execution (For Developers)
If you wish to view internal debugging logs:
1. Open PowerShell or Command Prompt.
2. Navigate to your project folder: `cd C:\Users\aaris\Downloads\draft02\laundry-app`
3. Activate the Python virtual environment: `.\venv\Scripts\Activate.ps1`
4. Start the server: `python app.py`
5. Open your web browser manually and navigate to `http://localhost:8000`.

---

## 2️⃣ Architecture: How the Application Works

LaundryLink operates on a modern, decoupled "Full-Stack" philosophy, utilizing bidirectional APIs and server-side Jinja templates.

```mermaid
graph TD
    A[User's Web Browser] -->|HTTP/WebSockets| B(Flask Backend App)
    B -->|Database Query| C[(SQLite Database)]
    C -->|Relational Data| B
    B -->|Processed Jinja Templates| A
```

### What Technology it Uses:
- **Frontend (Client-Side)**: HTML5 semantic layouts, vanilla JavaScript for interactiveness, and **Tailwind CSS** for rapid responsive modern configurations.
- **Backend (Server-Side)**: **Python 3** with the **Flask** microframework, routing all requests safely and securely.
- **Live Communication**: `Flask-SocketIO` for asynchronous, real-time WebSocket communication if necessary.
- **Authentication**: User data is encrypted natively via `bcrypt`, and the system integrates directly with **Google OAuth 2.0** for rapid 1-click browser logins.
- **Database**: **SQLite**, connected and structured dynamically using **SQLAlchemy ORM** (Object Relational Mapping).

---

## 3️⃣ User Manual (Customer Persona)

This logic focuses on how customers interface with the platform structure.

### 1. Registration & Authentication
```mermaid
sequenceDiagram
    actor Customer
    participant Frontend
    participant GoogleAuth
    participant Backend

    Customer->>Frontend: Clicks "Sign in with Google"
    Frontend->>GoogleAuth: Redirects for Permission
    GoogleAuth-->>Backend: Returns Validated Email Profile
    Backend->>Backend: Auto-Registers Customer Record
    Backend-->>Frontend: Logs User In
```
- Customers can quickly utilize the Google OAuth gateway, entirely bypassing manual form entries. The backend safely receives a callback token and forces an integrated customer profile.

### 2. Creating an Order Workflow
- Navigate to the **"Create Order"** platform tab.
- Customers can dynamically insert items into their laundry basket (e.g., Wash & Fold, Premium Dry Cleaning).
- Select pickup dates and link native database addresses perfectly integrated onto their profile.

### 3. Order Tracking (Real-Time)
- Click on **"Track Order"**.
- A real-time timeline acts sequentially tracking state-changes handled by the respective Provider.

---

## 4️⃣ Admin & Provider Operations Manual

This platform houses dedicated dashboard routes prioritizing management layers.

### Provider Dashboard Capabilities
- **Management Layer**: Providers receive notifications when a user in their service area queues an order in the database.
- They possess a unique control center to accept/reject incoming payloads, linking their provider ID effectively locking the transaction.
- They manually execute "Status Steps", mutating tracking rows ("Out for Pickup" `>` "In Process" `>` "Ready for Delivery"). 
- Add highly customized laundry services, attaching specific unit prices directly mapped back to their platform profile.

### Operations / Administrator Control
- **God-View Architecture**: Validated admin accounts implicitly bypass standard route guards, permitting universal traversal.
- Analyze aggregated statistical models: visualizing total platform revenue, total active customers vs. total providers, and parsing logs of recent activities directly in grid-format.

---

## 5️⃣ Database Logic: How Data is Stored

LaundryLink intelligently categorizes its transactional data utilizing a local relational SQLite database (`laundry.db`) mapped by strict generic Foreign Key models via SQLAlchemy.

```mermaid
erDiagram
    USER ||--o{ ORDER : places
    USER ||--o{ ADDRESS : owns
    PROVIDER ||--o{ SERVICE : provides
    PROVIDER ||--o{ ORDER : fulfills
    ORDER ||--o{ ORDER_ITEM : contains
    ORDER ||--o{ ORDER_TRACKING : tracks

    USER {
        Integer id PK
        String email
        String password_hash
        String user_type "customer/admin/provider"
    }
    
    ADDRESS {
        Integer id PK
        String address_line
        String city
    }

    PROVIDER {
        Integer id PK
        Integer user_id FK
        String business_name
    }

    ORDER {
        Integer id PK
        Integer customer_id FK
        Integer provider_id FK
        Date pickup_date
        Float total_amount
        String status
    }

    ORDER_ITEM {
        Integer id PK
        Integer order_id FK
        String garment_type
        Integer quantity
    }

    ORDER_TRACKING {
        Integer id PK
        Integer order_id FK
        String status
        DateTime timestamp
    }
```
*Diagram: The comprehensive entity-relationship (ER) mapping visualizing how a single generic User object creates addresses, generates Orders featuring finite Items, which are actively monitored via independent Tracking logic rows, all tethered to overarching centralized Provider entities.*

---
*(Generated by Antigravity for LaundryLink Build Configuration)*
