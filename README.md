# Fastapi deploy to Google Kubernets Engine using googleSDK

# 🚀 Architecture Flow

```
FastAPI App
    ↓
Docker Build
    ↓
Push Image to Google Artifact Registry
    ↓
Create GKE Cluster
    ↓
Deploy using Kubernetes YAML
    ↓
Access App using External IP
```

---

# 📁 Project Structure

```
fastapi-gke-demo/
│
├── app/
│   └── main.py
│
├── requirements.txt
├── Dockerfile
├── deployment.yaml
├── service.yaml
```

---

# 1️⃣ Create FastAPI App

## 📄 app/main.py

```
fromfastapiimportFastAPI

app=FastAPI()

@app.get("/")
defhome():
return {"message":"FastAPI running on GKE"}

@app.get("/health")
defhealth():
return {"status":"healthy"}
```

---

# 2️⃣ requirements.txt

```
fastapi
uvicorn
```

---

# 3️⃣ Create Dockerfile

## 📄 Dockerfile

```
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8080"]
```

---

# 4️⃣ Test Locally

## Build Image

```
docker build-t fastapi-gke-demo .
```

## Run Container

```
docker run-p8080:8080 fastapi-gke-demo
```

Open:

```
http://localhost:8080
```

Swagger Docs:

```
http://localhost:8080/docs
```

---

# 5️⃣ Install Google Cloud SDK

Download:

[Google Cloud SDK Download](https://cloud.google.com/sdk/docs/install?utm_source=chatgpt.com)

---

# 6️⃣ Login to Google Cloud

```
gcloud auth login
```

---

# 7️⃣ Create Google Cloud Project

```
gcloud projects create fastapi-gke-demo
```

Set Project:

```
gcloud configset project fastapi-gke-demo
```

---

# 8️⃣ Enable Required APIs

```
gcloud services enable container.googleapis.com
gcloud services enable artifactregistry.googleapis.com
```

---

# 9️⃣ Create Artifact Registry

```
gcloud artifacts repositories create fastapi-repo \
--repository-format=docker \
--location=asia-south1
```

---

# 🔟 Configure Docker Authentication

```
gcloud auth configure-docker asia-south1-docker.pkg.dev
```

---

# 1️⃣1️⃣ Build and Push Docker Image

## Replace PROJECT_ID

```
docker build-t asia-south1-docker.pkg.dev/PROJECT_ID/fastapi-repo/fastapi-app:v1 .
```

Push:

```
docker push asia-south1-docker.pkg.dev/PROJECT_ID/fastapi-repo/fastapi-app:v1
```

---

# 1️⃣2️⃣ Create GKE Cluster

## Simple Cluster

```
gcloud container clusters create fastapi-cluster \
--zone asia-south1-a \
--num-nodes1
```

---

# 1️⃣3️⃣ Connect kubectl to Cluster

```
gcloud container clusters get-credentials fastapi-cluster \
--zone asia-south1-a
```

---

# 1️⃣4️⃣ Create Kubernetes Deployment

## 📄 deployment.yaml

```
apiVersion: apps/v1
kind: Deployment
metadata:
  name: fastapi-deployment

spec:
  replicas: 2

  selector:
    matchLabels:
      app: fastapi

  template:
    metadata:
      labels:
        app: fastapi

    spec:
      containers:
      - name: fastapi-container
        image: asia-south1-docker.pkg.dev/PROJECT_ID/fastapi-repo/fastapi-app:v1

        ports:
        - containerPort: 8080
```

---

# 1️⃣5️⃣ Create Service

## 📄 service.yaml

```
apiVersion: v1
kind: Service

metadata:
  name: fastapi-service

spec:
  type: LoadBalancer

  selector:
    app: fastapi

  ports:
    - protocol: TCP
      port: 80
      targetPort: 8080
```

---

# 1️⃣6️⃣ Deploy to GKE

```
kubectl apply-f deployment.yaml
kubectl apply-fservice.yaml
```

---

# 1️⃣7️⃣ Check Deployment

## Pods

```
kubectlget pods
```

## Services

```
kubectlget svc
```

Wait 2–5 minutes.

You will get:

```
EXTERNAL-IP
```

---

# 1️⃣8️⃣ Open Application

```
http://EXTERNAL-IP
```

Swagger:

```
http://EXTERNAL-IP/docs
```

---

# ✅ Useful Kubernetes Commands

## View Pods

```
kubectlget pods
```

## View Logs

```
kubectl logs POD_NAME
```

## Describe Pod

```
kubectl describe pod POD_NAME
```

## Delete Deployment

```
kubectl delete deployment fastapi-deployment
```

---

# 🎯 Interview Explanation

You can say:

> I containerized a FastAPI application using Docker and deployed it to Google Kubernetes Engine.
> 
> 
> I created Kubernetes Deployment and Service YAML files for scaling and external access.
> 
> I used Artifact Registry for storing container images and exposed the application using a LoadBalancer service.
> 

---

# 🔥 Next Level Improvements

After this works, you can add:

- GitHub Actions CI/CD
- Helm Charts
- Ingress Controller
- HTTPS
- Horizontal Pod Autoscaler
- Monitoring with Prometheus & Grafana
- ArgoCD GitOps

---

# ⚡ Recommended Simple Flow for Today

Do only this today:

✅ FastAPI App

✅ Docker Build

✅ Push Image

✅ Create GKE Cluster

✅ Deploy YAML

✅ Access External IP

That itself is a very strong cloud project 🚀
