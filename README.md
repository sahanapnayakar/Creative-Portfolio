# 🌸 Creative Portfolio Web Application

A full-stack, aesthetically crafted **Portfolio Web Application** designed for **Sahana P Nayakar**. The application is architected following the **Model-View-Controller (MVC)** design pattern, powered by **Python Flask** on the backend, **SQLite** for database storage, **`uv`** for lightning-fast virtual environment management, and a custom **Vanilla HTML5, CSS3, JavaScript** frontend.

![Portfolio Preview](https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=800&q=80)

---

## 🌟 Key Features

1. **Aesthetic Reference Layout (Home Page)**:
   - Designed to match the warm beige palette, dual-layered image frame with rounded corners and diamond node accents, custom sweeping script typography (*Alex Brush* / *Pinyon Script*) paired with bold serif display fonts (*Bodoni Moda* / *Playfair Display*), 4-point sparkle star overlays, and name badge.
2. **MVC Architecture**:
   - **Models**: Handles SQLite database operations, schema definitions (`contacts`, `projects`, `certifications`, `skills`, `achievements`), and data models.
   - **Views**: Jinja2 templates (`base.html`, `home.html`, `about.html`, `projects.html`, `certification.html`, `skills.html`, `achievements.html`, `contact.html`).
   - **Controllers**: Modular Flask Blueprints managing web routes and REST API endpoints.
3. **RESTful Contact Form API**:
   - Asynchronous AJAX form submission using `fetch` API (`POST /api/contact`) with SQLite database persistence and real-time toast feedback.
4. **Environment Setup via `uv`**:
   - Uses `uv` (Ultra-fast Python package installer & environment manager) to create `.venv` and install dependencies cleanly.
5. **Multi-Page & Modular Structure**:
   - Dedicated pages for Home, About, Projects, Certification, Skills, Achievements, and Contact Form.

---

## 📁 Project Structure (MVC Model)

```
projectGenAi/
├── .venv/                         # Virtual environment managed by uv
├── backend/                       # BACKEND (Python / Flask Controllers & Models)
│   ├── controllers/
│   │   ├── contact_controller.py  # REST API Controller for contact submissions & queries
│   │   └── page_controller.py     # View Controller for page routing & data APIs
│   └── models/
│       ├── contact_model.py       # Contact data access layer (SQLite)
│       ├── data_model.py          # Portfolio data access layer (Projects, Skills, etc.)
│       └── database.py            # SQLite connection, schema init & seed data
├── frontend/                      # FRONTEND (Templates & Static Assets)
│   ├── static/
│   │   ├── css/
│   │   │   └── styles.css        # Warm beige design system, typography, & layouts
│   │   └── js/
│   │       └── main.js           # REST API client & UI interactions
│   └── templates/
│       ├── base.html             # Base layout with navbar, background blobs & footer
│       ├── home.html             # Home page (matches reference design layout)
│       ├── about.html            # About page
│       ├── projects.html         # Projects showcase page
│       ├── certification.html    # Certifications & credentials page
│       ├── skills.html           # Technical skills & progress bars page
│       ├── achievements.html     # Timeline of achievements page
│       └── contact.html          # Interactive contact form page
├── app.py                         # Application Entry Point & Flask Initialization
├── database.db                    # SQLite Database File (auto-generated)
├── pyproject.toml                 # Dependencies & project metadata for uv
├── requirements.txt               # Standard dependencies list
├── .gitignore                     # Git exclusion rules
└── README.md                      # Project documentation
```

---

## 🛠️ Technology Stack

- **Backend Framework**: Python 3.14 / Flask 3.1
- **Database**: SQLite3
- **Environment & Dependency Manager**: `uv`
- **Frontend Stack**: HTML5, Vanilla CSS3 (Custom Design Tokens), JavaScript (ES6+ Fetch API)
- **Typography & Icons**: Google Fonts (*Bodoni Moda*, *Playfair Display*, *Alex Brush*, *Outfit*), FontAwesome 6.4

---

## 🚀 Quick Start Guide

### 1. Prerequisites
Ensure Python 3.9+ and `uv` are installed on your machine.
If `uv` is not installed, install it via:
```bash
pip install uv
```

### 2. Create Virtual Environment with `uv`
```bash
uv venv .venv
```

### 3. Activate Virtual Environment
- **Windows (PowerShell)**:
  ```powershell
  .venv\Scripts\activate
  ```
- **macOS / Linux**:
  ```bash
  source .venv/bin/activate
  ```

### 4. Install Dependencies using `uv`
```bash
uv pip install -r requirements.txt
```

### 5. Run the Application
```bash
python app.py
```
Open your browser and navigate to: **`http://127.0.0.1:5000`**

---

## 📡 REST API Documentation

### 1. Submit Contact Form
- **Endpoint**: `POST /api/contact`
- **Headers**: `Content-Type: application/json`
- **Request Body**:
  ```json
  {
    "name": "Jane Doe",
    "email": "jane@example.com",
    "subject": "Project Inquiry",
    "message": "Hello Sahana, I would love to collaborate on a full-stack project!"
  }
  ```
- **Response (201 Created)**:
  ```json
  {
    "success": true,
    "message": "Thank you! Your message has been received.",
    "id": 1
  }
  ```

### 2. Retrieve Stored Messages
- **Endpoint**: `GET /api/contacts`
- **Response (200 OK)**:
  ```json
  {
    "success": true,
    "count": 1,
    "data": [
      {
        "id": 1,
        "name": "Jane Doe",
        "email": "jane@example.com",
        "subject": "Project Inquiry",
        "message": "Hello Sahana...",
        "created_at": "2026-08-04 14:00:00"
      }
    ]
  }
  ```

---

## 🤝 GitHub Pushing Guide

To push your repository to GitHub:
```bash
git init
git add .
git commit -m "Initial commit: Full-stack Portfolio Web Application (MVC, Flask, SQLite, uv)"
git branch -M main
git remote add origin https://github.com/your-username/portfolio-app.git
git push -u origin main
```

---

## 📄 License
This project is open-source under the MIT License. Developed for **Sahana P Nayakar**.
