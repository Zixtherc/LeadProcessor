# Lead Management System

A high-performance, asynchronous microservice architecture designed for receiving, validating, and processing marketing leads.

## System Components

* **Landing Service (Port 8000):** A FastAPI-based entry point that validates incoming leads via JWT and queues them into Redis.
* **Core API (Port 8001):** Provides endpoints for data retrieval and lead analytics.
* **Background Worker:** An independent process that consumes leads from Redis, performs deduplication, and persists data to PostgreSQL.

## Tech Stack

* **Framework:** FastAPI
* **Database:** PostgreSQL
* **Queue/Cache:** Redis
* **ORM:** SQLAlchemy (Async)
* **Migrations:** Alembic
* **Containerization:** Docker & Docker Compose
* **Security:** PyJWT

## Installation and Setup

### 1. Environment Setup
Clone the repository and create a virtual environment:

```bash
git clone <repository_url>
cd TestProject
python -m venv venv
# Windows:
./venv/Scripts/activate
# Linux/macOS:
source venv/bin/activate
pip install -r requirements.txt
```
### 2. Infrastructure
Launch PostgreSQL and Redis using Docker Compose:
```
docker-compose up -d
```
### 3. Configuration
Create a .env file in the root directory:
```
DATABASE_URL=postgresql+asyncpg://myuser:mypassword@localhost:5432/mydb
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your_secure_secret_key
ALGORITHM=HS256
```
### 4. Database Migrations
Apply the database schema:
```
alembic upgrade head
```

## Execution
To run the full system, start each component in a separate terminal session:

### Landing API:
```
uvicorn app.landing.main:app --port 8000
```
### Core API:
```
uvicorn app.core.main:app --port 8001
```
### Background Worker:
```
python -m app.core.work
```

## API Usage
### Lead Submission
To submit a lead, the request must include a valid JWT in the Authorization header.
#### Endpoint: POST http://localhost:8000/lead

### Payload:
```
{
  "name": "John Doe",
  "phone": "+1234567890",
  "country": "US",
  "offer_id": 1
}
```

### Example Request:
```
curl -X POST http://localhost:8000/lead \
     -H "Authorization: Bearer <your_jwt_token>" \
     -H "Content-Type: application/json" \
     -d '{"name": "John Doe", "phone": "+1234567890", "country": "US", "offer_id": 1}'
```


## Key Features
- Asynchronous Processing: Non-blocking I/O operations across the entire stack

- Lead Deduplication: Prevents duplicate entries by hashing (name + phone) with a 10-minute TTL in Redis

- Fault Tolerance: Redis broker ensures data safety if the database is unavailable

- Relational Integrity: Strict foreign key constraints between leads, offers, and affiliates