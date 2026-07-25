# Agricultural Product & Pesticide Management System

A desktop management application for agricultural products and pesticides built with **Java (Swing/AWT)**, integrated with a lightweight backend service built with **Python Flask** to handle localized product data and centralized image resources.

> Academic group project built for the Java Programming course to practice system integration, desktop UI/UX design, database connectivity, and cross-language communication via HTTP RESTful APIs.

## Features

- **Pesticide Product Catalog** — Full CRUD management (Create, Read, Update, Delete) for specialized agricultural products and pesticides (including Radiant, Voliam Targo, etc.).
- **Desktop Dashboard (Java GUI)** — Intuitive graphical user interface built with Java Swing/AWT, enabling store managers to search, filter, and track pesticide stock levels in real-time.
- **Cross-Language Integration** — Seamless communication between the Java Desktop client and the Python Flask backend server via HTTP requests.
- **Centralized Asset Server** — Static image repository hosted dynamically by the Flask API to serve high-quality product images back to the Java client application.
- **Robust Error Handling** — Centralized try-catch mechanisms to handle database connection drops and API network timeouts gracefully.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| **Frontend / Desktop App** | Java Core, Java Swing / AWT |
| **Backend Services** | Python 3, Flask Framework |
| **Database** | MySQL / SQL Server |
| **IDE / Tools** | IntelliJ IDEA, PyCharm, Git & GitHub |
| **Asset Delivery** | Local Static File Hosting via Flask |

## System Architecture

Java Desktop UI (Swing/AWT)
        |
        v
[HTTP Client]    ->  sends image requests and data sync calls
        |
Python Flask API  ->  processes routes & serves static resources
        |
Image_Products    ->  hosts pesticide images (Radiant, Voliam Targo, etc.)
        |
Local Database    ->  stores product catalog information and stock levels
## Getting Started

### Prerequisites
- Java 11 or higher installed locally
- Python 3.x with Flask installed

### Setup & Run

#### 1. Start the Flask Backend API
Navigate to the root directory and run the Flask server:
```bash
pip install flask
python FlaskAPI.py
```

The asset server will spin up locally at: http://localhost:5000
#### 2. Launch the Java Desktop App
- Open the LapTrinh_Java directory in IntelliJ IDEA.
- Make sure your local database service is running.
- Run the main driver file containing the public static void main(String[] args) method to launch the application.
API Endpoints (Python Flask)


| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Base health check endpoint, returns server status|
| GET | /static/pesticide/{filename}|Serves product images (e.g., Radiant.png, VoliamTargo.jpg) directly to the Java | 

#### Project Structure
agricultural-product-management/
├── LapTrinh_Java/          # Java source code for desktop application
├── Image_Products/         # Centralized pesticide images folder
│   └── Pesticide/          # Product visual assets (Radiant, Voliam Targo, etc.)
├── FlaskAPI.py             # Python Flask backend asset service
└── README.md               # Project documentation
#### Future Improvements
- Implement JWT/Session authentication for secure store manager logins.
- Migrate the local database connector to a centralized Spring Boot REST API backend.
- Add dynamic data analysis charts (using JFreeChart) to visualize monthly pesticide sales.
- Containerize the entire infrastructure using Docker Compose.
#### Authors
Built by the development team:
Dao Van Hieu — Lead Java Developer (UI/UX Design, CRUD Operations, Network Layer)
Le Quoc Trung — Backend Developer (Python Flask API, Asset Server Management)
Nguyen Dang Vinh Khang — Database Administrator (Schema Design, Query Optimization, Documentation)