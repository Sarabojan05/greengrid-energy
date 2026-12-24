# GreenGrid Energy
**Solar Farm Operations and Reliability Portal**

A cloud-hosted application for monitoring solar farm generation, facility status, and operational reliability.

## Features
- Solar farm generation dashboard
- Facility operational status
- Flask health endpoint
- Facility JSON API
- Docker containerization
- AWS EC2 deployment
- Terraform infrastructure provisioning
- Ansible configuration management
- Nginx reverse proxy
- Automated testing with Pytest
- GitHub Actions CI
- AWS CloudWatch monitoring

## Technology Stack

| Component | Technology |
|---|---|
| Application | Python, Flask |
| Frontend | HTML, CSS |
| Testing | Pytest |
| Containers | Docker |
| Cloud | AWS |
| Infrastructure | Terraform |
| Automation | Ansible |
| Web Server | Nginx |
| Monitoring | Amazon CloudWatch |
| CI/CD | GitHub Actions |
| Version Control | Git, GitHub |

## Facility Summary

| Facility | Generation | Target | Status |
|---|---:|---:|---|
| Coimbatore Solar Park | 480 kW | 500 kW | Operational |
| Madurai Solar Park | 210 kW | 350 kW | Warning |
| Tirunelveli Solar Park | 0 kW | 400 kW | Offline |

**Total generation: 690 kW**

## Application Endpoints

| Endpoint | Purpose |
|---|---|
| `/` | Main dashboard |
| `/health` | Application health check |
| `/api/facilities` | Facility JSON API |

## Run Locally

```bash
pip install -r requirements.txt
python app/main.py

```

Open `http://localhost:5000/`.

## Automated Tests

```bash
pytest -v
```

Four application tests have passed.

## Docker

```bash
docker build -t greengrid-energy:1.0 .
docker run -d --name greengrid-energy -p 5000:5000 greengrid-energy:1.0
```

## AWS Infrastructure

Deployed in AWS Mumbai region (`ap-south-1`).

Infrastructure includes:
- Amazon VPC and public subnet
- Internet Gateway and route table
- Security group
- Ubuntu EC2 instance
- Amazon S3 bucket

Terraform provisions the infrastructure.

## Ansible Automation

Ansible automates:
- Package updates
- Docker and Nginx installation
- Service management
- Application container deployment
- Nginx reverse proxy configuration

Run:

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
```

## Nginx Reverse Proxy

Nginx listens on port 80 and forwards requests to Flask on port 5000.

## GitHub Actions CI

- Runs on pushes and pull requests
- Sets up Python 3.11
- Installs dependencies
- Executes Pytest

The CI workflow has been successfully executed.

## AWS CloudWatch Monitoring

| Alarm | Metric | Threshold | State |
|---|---|---:|---|
| GreenGrid-EC2-High-CPU | CPUUtilization | 80% | OK |
| GreenGrid-EC2-Status-Check-Failed | StatusCheckFailed | 1 | OK |

Both alarms were verified in the OK state.

## Live Application

Dashboard: http://13.235.242.71/

Health check: http://13.235.242.71/health

Facility API: http://13.235.242.71/api/facilities

## Project Structure

```text
greengrid-energy/
├── app/
├── ansible/
├── terraform/
│   ├── aws/
│   └── azure/
├── tests/
├── monitoring/
├── docs/
├── screenshots/
├── .github/
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

Azure Terraform configuration and existing Azure resources are preserved.

## Project Validation

- Flask application tested
- Four Pytest tests passed
- Docker image built successfully
- Application deployed on AWS EC2
- Nginx reverse proxy configured
- Ansible deployment successful
- Ansible idempotency verified
- Terraform validation successful
- Terraform plan verified with no pending changes
- GitHub Actions CI successful
- Both CloudWatch alarms verified in the OK state
