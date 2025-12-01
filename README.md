# Dockerized Logging Platform
![Dashboard Preview](Dashboard.png)

A centralized logging solution built with **FastAPI**, **MongoDB**, and **Streamlit**.

## 📂 Project Structure
* **Backend:** FastAPI service for receiving logs (JSON) via REST API.
* **Database:** MongoDB for persistent storage of log records.
* **Frontend:** Streamlit dashboard for visualizing logs and metrics.

## 🚀 How to Run

### Prerequisites
* Docker and Docker Compose installed.

### Steps
1. Clone this repository (or unzip the folder).
2. Navigate to the project root:
   ```bash
   cd logging_project
## Build and start the services
docker compose up --build
## Access the Dashboard
http://localhost:8501
