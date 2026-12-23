# GreenGrid Energy

Solar Farm Operations and Reliability Portal.

## Features
- Solar farm generation dashboard
- Facility operational status
- Flask health endpoint
- Facility JSON API
- Docker deployment
- Automated application tests

## Run locally
pip install -r requirements.txt
python app/main.py

## Run tests
pytest -v

## Docker
docker build -t greengrid-energy:v1.0.0 .
docker run -d --name greengrid-energy -p 5001:5000 greengrid-energy:v1.0.0

## Health check
http://localhost:5001/health

## Facility Summary

| Facility | Generation | Target | Status |
|---|---:|---:|---|
| Coimbatore Solar Park | 480 kW | 500 kW | Operational |
| Madurai Solar Park | 210 kW | 350 kW | Warning |
| Tirunelveli Solar Park | 0 kW | 400 kW | Offline |

Total generation: 690 kW.
