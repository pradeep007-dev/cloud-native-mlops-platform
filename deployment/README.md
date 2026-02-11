# Deployment Guide – Cloud-Native MLOps Platform

## Overview

This document describes how the machine learning prediction service is deployed
using Docker. Containerization ensures consistent execution across development and
runtime environments.


## Why Docker is Used

Docker is used to:
- Package the API, model, and dependencies into a single unit
- Eliminate environment inconsistencies
- Simplify deployment and execution
- Align with MLOps best practices for model serving


## Deployment Components

- **Dockerfile**: Defines the container image
- **FastAPI + Uvicorn**: Runs the prediction service
- **Model Artifacts**: Loaded at container startup
- **Port Mapping**: Exposes the API externally


## Build the Docker Image

From the project root:

docker build -t mlops-api .

Run the Container

docker run -p 8005:8000 mlops-api

This maps the container’s internal port to the host machine.

Access the Service
API root:

http://127.0.0.1:8005/

Swagger UI:


http://127.0.0.1:8005/docs

Runtime Behavior

The latest versioned model is loaded at startup

Prediction requests are handled via REST endpoints

Uploaded datasets are processed without modifying code

Model metadata is accessible through monitoring endpoints

Summary

Docker enables the machine learning model to be deployed as a portable and
reproducible service. This approach reflects real-world ML deployment workflows
and ensures consistency between development and execution environments