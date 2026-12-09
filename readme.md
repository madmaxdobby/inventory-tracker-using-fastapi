# 📦 Inventory Tracker

A full-stack Inventory Management System built using **React.js, FastAPI, SQLAlchemy, and PostgreSQL**.

The application allows users to manage product inventory through a simple web interface. Users can add, view, update, delete, search, and sort products. The backend provides REST APIs using FastAPI, while PostgreSQL stores product information.

## 🚀 Live Demo

- **Frontend:** https://inventory-tracker-using-fastapi.vercel.app
- **Backend API:** https://inventory-tracker-using-fastapi.onrender.com
- **API Documentation:** https://inventory-tracker-using-fastapi.onrender.com/docs

## ✨ Features

- **Add Products:** Add new products with ID, name, description, price, and quantity.
- **View Products:** Display all available products.
- **Update Products:** Modify existing product information.
- **Delete Products:** Remove products from the inventory.
- **Search Products:** Search products using their ID, name, or description.
- **Sort Products:** Sort products by ID, name, price, and quantity.
- **Persistent Storage:** Store product information in a PostgreSQL database.
- **REST API:** Perform CRUD operations through FastAPI endpoints.
- **Interactive API Documentation:** Explore and test APIs using Swagger UI.

## 🛠️ Tech Stack

### Frontend
- React.js
- JavaScript
- HTML5
- CSS3
- Axios

### Backend
- Python
- FastAPI
- SQLAlchemy
- Pydantic

### Database
- PostgreSQL
- Supabase

### Deployment
- Vercel – Frontend hosting
- Render – Backend hosting
- Supabase – Cloud database

## 🏗️ Application Architecture

```text
              User
               |
               v
       React.js Frontend
            (Vercel)
               |
               | HTTP Requests
               | Axios
               v
        FastAPI Backend
            (Render)
               |
               | SQLAlchemy ORM
               v
          PostgreSQL
           (Supabase)
```

## 📂 Project Structure

```text
inventory-tracker/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── index.js
│   ├── package.json
│   └── package-lock.json
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── database.py
│   ├── database_models.py
│   └── requirements.txt
│
└── README.md
```

*Note: Adjust the folder structure above to match your actual repository.*

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/inventory-tracker.git
cd inventory-tracker
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

### 3. Database Configuration

Configure your PostgreSQL database connection in the backend.

Set the `DATABASE_URL` environment variable to your PostgreSQL connection string.

Example:

```text
DATABASE_URL=postgresql://username:password@host:port/database
```

Do not commit database credentials or `.env` files to GitHub.

### 4. Run the Backend

Start the FastAPI development server:

```bash
uvicorn main:app --reload
```

Backend will be available at:

```text
http://localhost:8000
```

Swagger API documentation:

```text
http://localhost:8000/docs
```

### 5. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Configure the backend API URL:

```text
REACT_APP_API_URL=http://localhost:8000
```

Start the React development server:

```bash
npm start
```

Frontend will be available at:

```text
http://localhost:3000
```

## 🔗 API Endpoints

The backend provides the following REST API endpoints:

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Home endpoint |
| GET | `/all_products` | Retrieve all products |
| GET | `/product/{id}` | Retrieve a product by ID |
| POST | `/product` | Add a new product |
| PUT | `/product/{id}` | Update an existing product |
| DELETE | `/product/{id}` | Delete a product |
| GET | `/about` | About endpoint |

### Example Product JSON

```json
{
    "id": 1,
    "name": "Laptop",
    "about": "Dell Laptop",
    "price": 55000,
    "quantity": 10
}
```

## 🔄 CRUD Operations

The application implements the four fundamental database operations:

| Operation | HTTP Method | Functionality |
|---|---|---|
| Create | POST | Add a new product |
| Read | GET | Retrieve product information |
| Update | PUT | Modify product information |
| Delete | DELETE | Remove a product |

## ☁️ Deployment

The application is deployed using three cloud platforms:

**Frontend – Vercel**
- Hosts the React application.
- Connects to the backend through Axios.
- Uses `REACT_APP_API_URL` to configure the backend URL.

**Backend – Render**
- Hosts the FastAPI application.
- Provides REST API endpoints.
- Connects to PostgreSQL using SQLAlchemy.

**Database – Supabase**
- Provides a managed PostgreSQL database.
- Stores product information persistently.
- Allows the backend to access database records through a connection string.

## 🎯 Learning Objectives

This project was developed to gain practical experience with:

- Building REST APIs using FastAPI.
- Understanding CRUD operations.
- Connecting Python applications with PostgreSQL.
- Using SQLAlchemy ORM for database operations.
- Developing frontend applications using React.
- Integrating frontend and backend using Axios.
- Managing cross-origin requests using CORS.
- Deploying full-stack applications using cloud platforms.
- Configuring environment variables for deployment.

## 🔮 Future Improvements

- User authentication and authorization.
- Product categories and filtering.
- Low-stock notifications.
- Inventory analytics and dashboard.
- Product image uploads.
- Export inventory reports to CSV or PDF.

## 👨‍💻 Author

**YOUR NAME**

GitHub: https://github.com/madmaxdobby/inventory-tracker-using-fastapi

---

⭐ If you find this project useful, consider giving it a star!g
