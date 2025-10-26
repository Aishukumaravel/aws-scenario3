# ☁️ Cloud Price AI — Dynamic Pricing Platform

## Overview
This project demonstrates a **Dynamic Pricing AI system** deployed on AWS using a modular architecture with EC2, S3, Lambda, Docker, and Flask microservices.

### Architecture Components
- **VPC + Security Groups** – Isolated network setup for APIs and databases.
- **EC2 + Docker Compose** – Hosts Pricing, Transaction, Analytics, and AI APIs.
- **S3 Bucket (Data Lake)** – Central storage for raw and processed data.
- **AWS Lambda** – Automated price recalculations on new data uploads.
- **AI Service** – Uses ML model to adjust prices dynamically based on demand/supply.

### Repository Structure
```
cloud-price-ai/
├── pricing-api/            # Handles price calculations
├── transaction-api/        # Processes transactions & billing
├── analytics-engine/       # Analyzes trends and logs
├── ai-service/             # ML-based price adjustment
├── lambda/                 # AWS Lambda automation
├── scripts/                # Helper deployment scripts
├── docker-compose.yml      # Run all modules locally
├── README.md               # Documentation
└── ci_cd_pipeline.md       # GitHub Actions automation
```

---

## 🚀 Setup Instructions

### 1️⃣ AWS Environment Setup
1. Create **VPC**, **subnets**, and **security groups** using AWS Console or Terraform.
2. Launch an **EC2 instance (Ubuntu 22.04)** and SSH into it.
3. Install Docker and Docker Compose:
   ```bash
   sudo apt update && sudo apt install -y docker.io docker-compose
   ```

### 2️⃣ Clone and Deploy
```bash
git clone https://github.com/yourusername/cloud-price-ai.git
cd cloud-price-ai
sudo docker-compose up -d
```

### 3️⃣ Data Lake + Lambda
- Upload transaction data to `s3://cloud-price-datalake/transactions/`.
- Lambda (`lambda_function.py`) auto-triggers to recalculate AI model outputs.

### 4️⃣ CI/CD Pipeline
Uses GitHub Actions for continuous deployment to EC2 via SSH and Docker.

---

## 🧠 AI Component
- Model: Linear Regression or XGBoost
- Input: Product category, demand index, stock levels
- Output: Dynamic price adjustments in real-time

---

## 📊 Monitoring
- CloudWatch for log aggregation.
- Grafana dashboard (optional) for performance visualization.

---

## 📄 License
MIT License
