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

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python app/main.py
```

Open http://localhost:5000/

## Automated Tests

```bash
pytest -v
```

Four application tests have passed.

## Docker

Build the image:

```bash
docker build -t greengrid-energy:1.0 .
```

Run the container:

```bash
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

Run the playbook:

```bash
ansible-playbook -i ansible/inventory.ini ansible/deploy.yml
```

## Nginx Reverse Proxy

Nginx listens on port 80 and forwards requests to the Flask application on port 5000.

## Live Application

Dashboard: http://13.235.242.71/

Health check: http://13.235.242.71/health

Facility API: http://13.235.242.71/api/facilities

Public access depends on AWS security group rules and the EC2 public IP.

## Project Structure

```text
greengrid-energy/
├── app/
├── ansible/
├── terraform/
│   └── aws/
├── tests/
├── monitoring/
├── docs/
├── screenshots/
├── Dockerfile
├── requirements.txt
├── README.md
└── .gitignore
```

## Project Validation

- Flask application tested
- Four Pytest tests passed
- Docker image built successfully
- Application deployed on AWS EC2
- Nginx reverse proxy configured
- Ansible deployment successful
- Ansible idempotency verified

## Author
