## Introduction

DailySpend is a personal finance tracking application built using Python and Flask. It helps users manage their daily expenses and income, monitor their total balance, and keep track of financial transactions in one place.

The application uses PostgreSQL for data storage and Docker with Docker Compose for containerization and application deployment.

## Features

- Add and track daily expenses.
- Record income transactions.
- View total income, expenses, and available balance.
- View recent transactions in date order.
- Store financial records in PostgreSQL.
- Persistent database storage using Docker volumes.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| PostgreSQL | Relational database |
| HTML & CSS | Frontend structure and styling |
| Bootstrap | Responsive UI |
| Docker | Application containerization |
| Docker Compose | Multi-container management |

## Application Architecture

```mermaid
flowchart TD
    A[User / Browser] -->|HTTP Port 5000| B[Flask Application]
    B -->|Database Queries| C[PostgreSQL Database]
    C --> D[(Docker Persistent Volume)]
    E[Docker Compose] -.-> B
    E -.-> C
```

## Docker Architecture

The application runs using two main services:

- **Web:** Flask application running inside a Python Docker container.
- **Database:** PostgreSQL 16 running in a separate container.

Docker Compose manages both services and provides networking between them.

A named Docker volume is used to preserve PostgreSQL data even when containers are recreated.

## Project Structure

Dailyspend/
│
├── app/
│   └── app.py
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md

## Run the Application

Make sure Docker Desktop is running.

Start the application:

docker compose up -d

Access the application:

http://localhost:5000

Stop the application:

docker compose down

**Note:** The current Compose configuration reuses an existing external PostgreSQL volume from the development environment. For a fresh installation on another machine, configure a new named volume in `docker-compose.yml` before starting the application.

## Learning Objectives

This project was developed as a practical learning exercise to understand:

- Flask application development.
- PostgreSQL database integration.
- Docker image creation and container management.
- Docker networking and port mapping.
- Docker Compose for multi-container applications.
- Persistent storage using Docker volumes.
