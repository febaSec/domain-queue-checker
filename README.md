# Domain Queue Checker 🌐🐍 (Dockerized)

Domain Queue Checker is a Dockerized Python application that uses Redis as a task queue to distribute domain availability checks between producer and worker services. It demonstrates asynchronous task processing, containerized microservices, and centralized logging.

## 🌟 Why this project?

### Learn Producer–Consumer Architecture

The project demonstrates how distributed services communicate through a shared Redis queue.

### Dockerized Environment

All components run inside isolated Docker containers, making the project portable and easy to deploy.

### Queue-Based Processing

Instead of processing domains sequentially, tasks are placed into a Redis queue where worker services consume them independently.

---

## 🚀 Quick Start

### Clone the repository

```bash
git clone https://github.com/febaSec/domain-queue-checker.git
cd domain-queue-checker
```

### Add domains

Edit the input file:

```text
src/domains.txt
```

Example:

```text
google.com
github.com
example.com
```

### Start the application

```bash
docker compose up --build
```

---

## 🔍 Features

- Producer–Consumer architecture
- Redis task queue
- Concurrent domain processing
- HTTP status code verification
- Automatic retry when Redis is unavailable
- Centralized logging
- Dockerized deployment

---

## ⚙️ Architecture

```text
domains.txt
      │
      ▼
 Producer
      │
      ▼
 Redis Queue
      │
      ▼
 Worker
      │
      ▼
HTTP Request
      │
      ▼
 Application Logs
```

---

## 🛠️ Stack

- Python 3.12
- Docker
- Docker Compose
- Redis
- Requests
- Logging

---

## 📁 Project Structure

```text
Domain-Queue-Checker/
├── docker-compose.yml
├── Dockerfile
├── requirements.txt
├── src/
│   ├── producer.py
│   ├── worker.py
│   ├── logger.py
│   └── domains.txt
├── logs/
└── README.md
```

---

## 📊 Output

Example console output:

```text
Producer began to add tasks to the queue...

Adding [google.com]
Adding [github.com]

Worker started...

google.com - Status: 200
github.com - Status: 200
example.com - Status: 404
```

Application logs are also written to:

```text
logs/output.log
```

---

## 📋 Requirements

- Docker
- Docker Compose

---

## 📄 License

This project is licensed under the MIT License.
See `LICENSE` for more information.
