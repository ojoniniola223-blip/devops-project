# Automated DevOps CI/CD Pipeline on Ubuntu VM

End-to-end automated server provisioning, containerization, and continuous deployment pipeline running on an Ubuntu Linux VM with a GitHub Actions self-hosted runner.

## Architecture Overview

text
[Developer Push to main]
          |
          v
[GitHub Repository & Actions]
          |
          v  (Self-Hosted Runner over outbound HTTPS)
[Ubuntu VM (192.168.56.101)]
  |-- 1. Run automated Python syntax checks
  |-- 2. Build Docker image (FastAPI)
  |-- 3. Deploy via Docker Compose
          |
          v
[Nginx Reverse Proxy (:80)] ---> [FastAPI App (:8000)]


## Tech Stack
* *Infrastructure & Provisioning:* VirtualBox, Ubuntu Linux, SSH Key Auth, Ansible (`ansible/setup.yml`), UFW Firewall
* *Containerization & Reverse Proxy:* Docker, Docker Compose, Nginx (nginx.conf), Python FastAPI (app.py)
* *CI/CD Automation:* GitHub Actions Self-Hosted Runner (.github/workflows/deploy.yml)

## Project Structure
* ansible/setup.yml — Idempotent Ansible playbook to install Docker Engine, configure user permissions, and enable UFW firewall rules (22, 80, 443).
* app.py & requirements.txt — FastAPI web application exposing / and /health endpoints.
* Dockerfile — Multi-step container build running as a non-root user with a built-in HEALTHCHECK.
* nginx.conf & docker-compose.yml — Multi-container stack routing HTTP port 80 through Nginx to FastAPI on port 8000.
* .github/workflows/deploy.yml — Automated CI/CD pipeline triggered on every push to main.

## How It Works
1. *Server Provisioning:* Run sudo ansible-playbook ansible/setup.yml on a fresh Ubuntu server to install Docker and lock down firewall ports.
2. *Continuous Deployment:* Any commit pushed to main triggers the self-hosted runner on the VM to test the code, rebuild the container images, restart Docker Compose, and verify http://localhost/health.
