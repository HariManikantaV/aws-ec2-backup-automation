# AWS EC2 Auto Backup Automation 🚀

## 📌 Project Overview
This project automatically creates snapshots of all EC2 instance volumes using AWS Lambda and Python (Boto3).

## 🛠️ Tech Stack
- AWS Lambda
- EC2
- CloudWatch
- IAM
- Python (Boto3)

## ⚙️ Features
- Auto snapshot creation
- Serverless architecture
- Scheduled execution using CloudWatch

## 🚀 Setup Steps

### 1️⃣ Create IAM Role
- Attach policy from policy.json

### 2️⃣ Deploy Lambda
```
chmod +x deploy.sh
./deploy.sh
```
### 3️⃣ Add CloudWatch Trigger
- Schedule: cron(0 12 * * ? *)  # daily

## 📂 Output
- Snapshots created in EC2 console

## 📈 Resume Points
- Built serverless backup automation using AWS Lambda
- Automated EC2 snapshot lifecycle
- Implemented IAM least privilege access

## ⭐ Future Enhancements
- Delete old snapshots
- Add tagging
- SNS notifications

# ============================================================
# 🔥 GITHUB PUSH COMMANDS
# ============================================================
# git init
# git add .
# git commit -m "Initial commit - AWS EC2 Backup Automation"
# git branch -M main
# git remote add origin <YOUR_GITHUB_REPO_URL>
# git push -u origin main