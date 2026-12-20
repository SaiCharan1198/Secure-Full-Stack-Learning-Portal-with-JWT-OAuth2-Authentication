# Personalised Learning Path System & Secure Student Portal

[![Python](https://img.shields.io/badge/Language-Python%203.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Framework-Flask%203.x-black?logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-red?logo=sqlite&logoColor=white)](https://www.sqlalchemy.org/)
[![Security](https://img.shields.io/badge/Security-Bcrypt%20Password%20Hashing-success)](#security--authentication-architecture)
[![Frontend](https://img.shields.io/badge/Frontend-HTML5%20%2F%20Bootstrap-orange?logo=html5&logoColor=white)](#client-interface--templates)

An end-to-end full-stack web application designed for personalized higher-education curriculum planning, skill track progression, and digital resource management. Built with **Flask**, **SQLAlchemy ORM**, and **Jinja2 templates**, featuring secure session management and salted password hashing with **Bcrypt**.

---

## 📌 Executive Summary & Project Deliverables

| Metric / Feature | Implementation Details | Academic / Industry Benefit |
| :--- | :--- | :--- |
| **Backend Architecture** | Modular Flask Application (`app.py`, `models.py`, `config.py`) | Decoupled business logic & MVC architecture |
| **Authentication Engine** | Salted password hashing via `bcrypt` + Flask Sessions | Defense against dictionary attacks & session hijacking |
| **Database Tier** | Relational schema mapped via SQLAlchemy ORM | Automated schema migration & SQL injection protection |
| **Client Interface** | Dynamic Jinja2 templates (`templates/`) | Personalized views for course progress & e-resources |

---

## 🏗️ Application Architecture & User Journey

```mermaid
flowchart TD
    A[Student / User] -->|HTTP Request| B[Flask Web Gateway]
    B --> C{Session Authenticated?}
    
    C -->|No| D[Login / Register View]
    D -->|Submit Credentials| E[Bcrypt Hash Validation]
    E -->|Success| F[Initialize Server Session]
    
    C -->|Yes| G[Personalized Learning Dashboard]
    F --> G
    
    G --> H[Learning Tracks & Progression]
    G --> I[E-Resources & Reference Catalog]
    G --> J[User Profile & Account Security]
    
    H & I & J -->|ORM Queries| K[(SQLite Database via SQLAlchemy)]
```

---

## ⚙️ Core Technical Capabilities

### 1. Security & Authentication Architecture
* **Cryptographic Hashing:** Passwords are salted and hashed using `bcrypt` prior to database persistence; plaintext credentials are never logged or stored.
* **Session Management:** Secure server-side user session tracking with automated session invalidation on logout.
* **Input Validation:** Sanitized form handling and regex validation to prevent injection vectors.

### 2. Database Modeling & ORM Integration (`models.py`)
* **User Accounts:** Manages student identity credentials, registration timestamps, and profile metadata.
* **Curriculum Data:** Stores module hierarchies, learning goals, and associated academic tracks.
* **Automated Table Bootstrapping:** Database tables are verified and initialized automatically on startup (`database_setup.py`).

### 3. Dynamic Student Frontend (`templates/`)
* **`dashboard.html`:** Central analytics hub summarizing active tracks, completed milestones, and pending modules.
* **`learning_track.html`:** Detailed roadmap view guiding students through sequential competencies.
* **`eResources.html`:** Digital library organizing external academic materials, articles, and references.
* **`login.html` & `register.html`:** Clean user onboarding with responsive validation feedback.

---

## 📂 Repository File Structure

```text
├── README.md                                                       # Master project documentation & architecture
├── .gitignore                                                      # Git exclusions (db, cache, venv)
├── docs/                                                           # Technical reports & slide decks
│   ├── Personalised-Learning-Path-System-Report.pdf                # Comprehensive 28-page technical specification
│   └── Personalised-Learning-Path-System-Presentation.pptx         # Architecture & defense presentation deck
├── backend/                                                        # Application controller & data layer
│   ├── app.py                                                      # Core Flask routing & controller engine
│   ├── models.py                                                   # SQLAlchemy database models & schemas
│   ├── config.py                                                   # Application environment configuration
│   ├── database_setup.py                                           # Automated table creation script
│   └── requirements.txt                                            # Pinned Python package dependencies
└── templates/                                                      # Frontend Jinja2 HTML templates
    ├── dashboard.html                                              # Student progress overview
    ├── index.html                                                  # Public portal landing page
    ├── learning_track.html                                         # Curriculum path progression view
    ├── eResources.html                                             # Curated academic resource catalog
    ├── login.html                                                  # Secure user authentication
    ├── register.html                                               # Student account creation
    ├── forgot_password.html                                        # Password recovery workflow
    └── logout.html                                                 # Session termination page
```
---

## 🚀 Quickstart & Local Setup

### 1. Clone the Repository
```bash
git clone https://github.com/SaiCharan1198/Secure-Full-Stack-Learning-Portal-with-JWT-OAuth2-Authentication.git
cd Secure-Full-Stack-Learning-Portal-with-JWT-OAuth2-Authentication
```

### 2. Configure Virtual Environment & Dependencies
```bash
python3 -m venv venv
source venv/bin/activate    # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Initialize Database & Run Application
```bash
python database_setup.py
python app.py
```
* The application launches by default on **`http://127.0.0.1:5000`**.

---

## 📑 Technical Documentation & Deliverables

* 📄 **[Technical Engineering Report](./Pesonalised%20Learning%20Path%20System%20Report%20-%2020041614.pdf):** Complete documentation covering user requirements, entity-relationship diagrams (ERD), application workflows, and testing matrices.
* 📊 **[Executive Presentation Deck](./Presentation%20file.pptx):** Project walkthrough deck demonstrating the learning path algorithms and portal features.

---

## 👤 Author
**Sai Charan**  
*Student ID: 20041614*  
*MSc in Information Systems & Software Engineering*  
* [GitHub Profile](https://github.com/SaiCharan1198)
