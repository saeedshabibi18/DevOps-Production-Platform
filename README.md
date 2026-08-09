# 🚀 DevOps Production Platform

A production-grade end-to-end DevOps platform demonstrating 
real-world containerization, orchestration, CI/CD automation, 
and observability — built from scratch.

> **Status: 🔨 Actively Building — Updated Daily**

---

## 🏗️ Architecture Overview

Developer pushes code
↓
GitHub Actions CI/CD (Coming Day 3)
↓
Docker image built + pushed to Docker Hub
↓
Kubernetes deploys on Minikube/AWS EKS
↓
Prometheus + Grafana monitors everything
↓
Loki collects all logs


---

## 📦 Tech Stack

| Layer | Technology |
|-------|-----------|
| Application | Python Flask + PostgreSQL |
| Containerization | Docker + Docker Compose |
| Container Registry | Docker Hub |
| CI/CD | GitHub Actions (Day 3) |
| Orchestration | Kubernetes (Minikube → AWS EKS) |
| Infrastructure | Terraform (Day 4) |
| Monitoring | Prometheus + Grafana |
| Logging | Loki + Promtail |
| Alerting | Alertmanager |

---

## 📁 Project Structure

devops-production-platform/
│
├── app/ # Flask Application
│ ├── app.py # Main application
│ ├── requirements.txt # Python dependencies
│ ├── Dockerfile # Multi-stage production Dockerfile
│ └── init.sql # Database initialization
│
├── k8s/ # Kubernetes Manifests
│ ├── namespace.yaml # Isolated environment
│ ├── postgres-secret.yaml # Credentials (Base64)
│ ├── postgres-configmap.yaml # Database init script
│ ├── postgres-pvc.yaml # Persistent storage
│ ├── postgres-deployment.yaml # PostgreSQL deployment
│ ├── postgres-service.yaml # PostgreSQL internal service
│ ├── api-deployment.yaml # Flask API (2 replicas)
│ └── api-service.yaml # Flask API NodePort service
│
├── .github/
│ └── workflows/
│ └── deploy.yml # CI/CD Pipeline (Coming Day 3)
│
└── README.md


---

## ✅ What's Been Built

### Day 1 — Flask API + Docker
- [x] Production Flask REST API with 4 endpoints
- [x] PostgreSQL database with 10 sample products
- [x] Multi-stage Dockerfile (Alpine Linux + Gunicorn)
- [x] Docker Compose for local development
- [x] Health check endpoint for Kubernetes probes

### Day 2 — Kubernetes Deployment
- [x] Namespace for environment isolation
- [x] Secrets for secure credential management
- [x] ConfigMap for database initialization
- [x] PVC for persistent PostgreSQL storage
- [x] PostgreSQL Deployment with liveness + readiness probes
- [x] Flask API Deployment with 2 replicas (High Availability)
- [x] ClusterIP Service for internal PostgreSQL communication
- [x] NodePort Service for external API access
- [x] Kubernetes self-healing verified
- [x] Rolling updates tested
- [x] Load balancing across 2 Flask pods

### Day 3 — CI/CD Pipeline (Coming)
- [ ] GitHub Actions workflow
- [ ] Automated Docker image build + push
- [ ] Kubernetes rolling update on every push

### Day 4 — Terraform (Coming)
- [ ] AWS VPC + EKS provisioning
- [ ] Infrastructure as Code

### Day 5 — Monitoring (Coming)
- [ ] Prometheus metrics collection
- [ ] Grafana dashboards
- [ ] Alertmanager notifications
- [ ] Loki log aggregation

---

## 🚀 Quick Start

### Prerequisites
- Docker Desktop
- Minikube
- kubectl
- Python 3.11+

### Run Locally with Docker Compose
```bash
git clone https://github.com/saeedshabihi18/devops-production-platform.git
cd devops-production-platform
docker compose up --build -d
```

Access:
- API: http://localhost:5000
- Health: http://localhost:5000/health
- Products: http://localhost:5000/products

### Deploy on Kubernetes
```bash
# Start Minikube
minikube start

# Deploy everything with one command
kubectl apply -f k8s/

# Verify all pods running
kubectl get all -n devops-platform

# Access API
kubectl port-forward service/api-service 5000:5000 -n devops-platform
```

---

## 📡 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | API information |
| `/health` | GET | Health check for Kubernetes probes |
| `/products` | GET | Get all products |
| `/products/<id>` | GET | Get single product |

---

## 🔑 Key Concepts Demonstrated

| Concept | Implementation |
|---------|---------------|
| Self Healing | Kubernetes restarts crashed pods automatically |
| High Availability | 2 Flask replicas — zero downtime |
| Rolling Updates | Zero downtime deployments |
| Load Balancing | Traffic distributed across pods |
| Secrets Management | Credentials never hardcoded |
| Persistent Storage | Data survives pod restarts |
| Service Discovery | Pods communicate by name not IP |
| Health Probes | Liveness + Readiness on all containers |
| ConfigMap | Non-sensitive config mounted as files |

---

## 👨‍💻 Author

**Saeed Shabibi**
- 🌐 Live Project: [techcode.online](https://techcode.online)
- 💼 LinkedIn: [linkedin.com/in/saeed-shabibi1800](https://linkedin.com/in/saeed-shabibi1800)
- 🐙 GitHub: [github.com/saeedshabihi18](https://github.com/saeedshabihi18)
- 📧 saeed.a.shabibi@gmail.com

---

> ⭐ Star this repo if you find it useful!
> 🔔 Watch for daily updates as this platform grows!

Now initialize and push:

bash
cd /d/vs\ code/devops-production-platform

# Initialize git
git init

# Add README
# Create README.md and paste the content above

# Stage everything
git add .

# First commit
git commit -m "initial: day1 flask api + day2 kubernetes manifests"

# Add remote
git remote add origin https://github.com/saeedshabihi18/devops-production-platform.git

# Push
git push -u origin main