# AWS Event-Driven Automation Projects (Terraform + EventBridge)

This repository contains **production-ready AWS automation projects** built using **Terraform**, **EventBridge**, and **Lambda**.

Each project solves a real-world cloud operations problem such as cost optimization, security monitoring, automated remediation, and deployment automation.



---

## ✅ Requirements

- Terraform >= 1.5
- AWS CLI configured
- Python 3.9+
- IAM permissions for:
  - Lambda
  - EventBridge
  - SNS
  - EC2 / RDS
  - Cost Explorer
  - AWS Config

---

## 🔧 common.tfvars

```hcl
region = "us-east-1"

environment = "dev"
alert_email = "your-email@example.com"

# Time-based automation
start_hour = "08"
stop_hour  = "20"

# Snapshot cleanup
snapshot_retention_days = 7

# GitHub deployment
github_repo   = "org/repository"
github_branch = "main"

# ECS deployment
cluster_name = "demo-cluster"
service_name = "demo-service"

# Global flags
send_notification = true
```
---
## 🚀 PROJECTS
### Restart Stuck EC2 Instances Automatically

Automatically restarts EC2 instances when they enter an unhealthy or stopped state.

Flow
```bash
EC2 State Change → EventBridge → Lambda → Restart Instance
```
Use Case

* Recover crashed EC2 instances
* Improve availability
* Zero manual intervention

### IAM User Activity Alerts

Detects sensitive IAM activity such as:

- CreateUser
- DeleteUser
- AttachUserPolicy

Flow
```bash
CloudTrail → EventBridge → Lambda → SNS (Email/SMS)
```
### Clean Up Old EBS Snapshots

Automatically deletes unused EBS snapshots older than a defined number of days.

Features

- Skips snapshots attached to running instances
- Reduces AWS costs

Flow
```bash
EventBridge (cron) → Lambda → EC2
```

### Reboot RDS Before Peak Traffic hour start

Reboots RDS instances before expected traffic spikes.

Flow
```bash
EventBridge (cron) → Lambda → RDS
```

### Stop / Start Dev Environments Automatically

Automatically shuts down non-production resources after work hours and starts them in the morning.

Supported Resources
- EC2
- RDS
- You can add as per your need

Flow
```bash
EventBridge → Lambda → AWS APIs
```
### Daily AWS Cost Report

Sends daily AWS cost breakdown via email.

Features

- Service-wise cost breakdown
- Daily automation

Flow
```bash
EventBridge → Lambda → Cost Explorer → SES
```

### AWS Health Event Alerts

Receive alerts when AWS experiences outages or service degradation.

Flow
```bash
AWS Health → EventBridge → Lambda → SNS
```

### Enforce Tagging Policy (AWS Config)

Ensures all resources have required tags.

Example Required Tags

- Environment
- Owner
- Project

Flow
```bash
Resource Created → AWS Config Rule → Auto-Tag or Alert
```

### GitHub → Auto Deployment (No CI/CD Tool)

Triggers deployment automatically when code is pushed to GitHub.

Flow
```bash
GitHub Webhook → EventBridge → Lambda → ECS Deployment
```
Benefits

- No CI/CD cost
- Fully serverless
- Event-driven architecture

## ▶️ Deploy Any Module
```bash
cd modules/<module_name>

terraform init
terraform plan -var-file=../../common.tfvars
terraform apply -var-file=../../common.tfvars

🧹 Destroy Resources
terraform destroy -var-file=../../common.tfvars
``` 
## 🧠 Best Practices Used

- Infrastructure as Code

- Event-driven architecture

- Least-privilege IAM

- Cost optimization

- Production-safe defaults

## 📌 Future Enhancements

- Multi-account support

- Slack / Teams notifications

- Centralized observability

- Terraform Cloud support