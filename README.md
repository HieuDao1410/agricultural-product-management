# AI-Powered Agricultural Product & Pest Management System

A full-stack web application built with **Java Spring Boot**, **Thymeleaf**, and **MySQL**, integrated with a **Python Flask + YOLOv8** computer vision microservice to identify rice pests from uploaded images, recommend matching pesticides, manage e-commerce orders, and send real-time **Telegram Bot** alerts.

> Academic group project (3 members) built to practice full-stack web development, role-based security, relational database design, and cross-language microservice integration (Java Spring Boot ↔ Python Flask AI).

## Key Features

- **AI Rice Pest Detection (YOLOv8 + Flask):** Upload a pest image from the web UI; Spring Boot forwards it to the Python Flask microservice (`POST /predict`) via `RestTemplate`, classifies **8 rice pest species**, displays pest biology/damage/treatment guidance, and recommends matching pesticides.
- **Agricultural Product Storefront & Cart:** Browse and search pesticides, view product details, manage shopping cart items, place orders, and receive order status notifications.
- **Role-Based Admin & Customer Portals:** Built with **Spring Security** supporting login, registration, account lock handling, customer profile management, and admin dashboards for products, orders, and user management.
- **Telegram Bot Alerts:** Automatically sends formatted Markdown notifications via the Telegram Bot API when pests are detected (optional; enabled via environment variables).
- **Relational Data Persistence:** Structured MySQL schema managing `User`, `Product`, `Insect`, `CartItem`, `Order`, `OrderDetail`, and `DetectionHistory`.

## Supported Rice Pest Classes (YOLOv8)

| Class ID | Label Slug | Vietnamese Name |
| :---: | :--- | :--- |
| 0 | `sau_cuon_la_nho` | Sâu cuốn lá nhỏ |
| 1 | `ngai_buom_dem` | Ngài bướm đêm |
| 2 | `sau_duc_than_2_cham` | Sâu đục thân 2 chấm |
| 3 | `muoi_hanh` | Muỗi hành |
| 4 | `ray_nau` | Rầy nâu |
| 5 | `ray_lung_trang` | Rầy lưng trắng |
| 6 | `voi_voi_hai_lua` | Vòi voi hại lúa |
| 7 | `ray_xanh_hai_lua` | Rầy xanh hại lúa |

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Backend Web App** | Java 17, Spring Boot 3.5, Spring MVC, Spring Data JPA (Hibernate), Spring Security |
| **Frontend** | Thymeleaf, HTML5, CSS3, JavaScript |
| **AI Microservice** | Python 3, Flask, Ultralytics YOLOv8 (`yolov8n_pest_model_v2_final.pt`) |
| **Database** | MySQL 8 |
| **Notifications** | Telegram Bot API |
| **Build & Tools** | Maven, Git, GitHub, IntelliJ IDEA |

## System Architecture

```text
Browser (HTML5 / CSS3 / JS / Thymeleaf)
        │
        ▼
Spring Boot Web Application (Java 17 — port 8080)
  ├── Spring Security (Role-Based Auth: Admin / User)
  ├── Storefront, Cart, Order & Admin Management ──► MySQL (pest_db)
  ├── TelegramService ──────────────────────────────► Telegram Bot API
  └── DetectionService (RestTemplate multipart)
                │
                ▼  POST /predict
Python Flask AI Microservice (port 5000)
  └── YOLOv8 Model (yolov8n_pest_model_v2_final.pt) ──► Predicted Pest Slug
```

## Project Structure

```text
agricultural-product-management/
├── pest-management/                  # Spring Boot web application (Maven)
│   ├── pom.xml
│   └── src/main/
│       ├── java/com/example/pest_management/
│       │   ├── config/               # SecurityConfig, WebConfig, DataInitializer
│       │   ├── controller/           # Detection, Product, Cart, Admin, Auth, Profile
│       │   ├── entity/               # User, Product, Insect, Order, OrderDetail, CartItem, DetectionHistory
│       │   ├── repository/           # Spring Data JPA repositories
│       │   └── service/              # DetectionService, TelegramService, Order/Cart/Product/User services
│       └── resources/
│           ├── application.properties
│           └── templates/            # Thymeleaf HTML views (user & admin)
├── FlaskAPI.py                       # Python Flask YOLOv8 inference service
├── requirements.txt                  # Python dependencies
├── yolov8n_pest_model_v2_final.pt    # Trained YOLOv8 pest detection weights
├── Image_Products/                   # Sample product & test pest images
└── README.md
```

## Getting Started

### Prerequisites
- **Java 17+**
- **MySQL 8+** running locally
- **Python 3.9+** with `pip`

### 1. Start the Python Flask AI Service
```bash
pip install -r requirements.txt
python FlaskAPI.py
```
The AI service runs at `http://localhost:5000` (`GET /health` for status, `POST /predict` for image inference).

### 2. Configure Environment Variables & Run Spring Boot
Set your database credentials (and optional Telegram credentials) as environment variables:

```bash
export DB_URL="jdbc:mysql://localhost:3306/pest_db?createDatabaseIfNotExist=true&useSSL=false&serverTimezone=UTC&allowPublicKeyRetrieval=true"
export DB_USERNAME="root"
export DB_PASSWORD="your_mysql_password"

# Optional: enable Telegram alerts
export TELEGRAM_BOT_TOKEN="your_telegram_bot_token"
export TELEGRAM_CHAT_ID="your_telegram_chat_id"
```

Run the Spring Boot application:
```bash
cd pest-management
./mvnw spring-boot:run
```
Open `http://localhost:8080` in your browser.

## Python AI Service Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check returning model load status |
| `POST` | `/predict` | Accepts `multipart/form-data` (`file`) and returns the predicted pest slug or `unknown` |

## Team

- **Dao Van Hieu** — Java Backend & System Integration Developer
- **Le Quoc Trung** — Python Flask & AI Integration Developer
- **Nguyen Dang Vinh Khang** — Database Design & Documentation
