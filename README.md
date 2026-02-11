# Cloud-Native MLOps Platform for Sales Prediction

## Overview

This project implements a cloud-native, end-to-end Machine Learning Operations (MLOps)
platform for sales prediction. The system operationalizes machine learning models by
integrating data preprocessing, model training, versioning, API-based inference, and
containerized deployment into a single reproducible pipeline.

The primary focus of the project is on system design, deployment practices, and MLOps
principles rather than on maximizing predictive accuracy.

---

## Key Contributions

- End-to-end ML pipeline from data ingestion to deployment
- Feature engineering with temporal context
- Dataset-agnostic CSV ingestion with runtime schema validation
- Model versioning and metadata tracking
- RESTful prediction API
- Docker-based containerized deployment
- Monitoring and model introspection endpoints

---

## Architecture Overview

The system is structured into modular components:

- **Data Processing**: Feature engineering and dataset preparation
- **Model Training**: Supervised learning with evaluation and versioning
- **Model Serving**: API-based inference using FastAPI
- **Deployment**: Containerized execution using Docker

---

## Project Structure

cloud-native-mlops-platform/
│
├── api/
│ └── app.py # Prediction and ingestion API
│
├── processing/
│ ├── preprocess_data.py # Feature engineering
│ └── train_model.py # Training, evaluation, versioning
│
├── model/
│ ├── versions/ # Versioned trained models
│ └── metadata.json # Training metadata
│
├── uploads/ # Runtime uploaded datasets
│
├── docs/ # Architecture, methodology, evaluation
│
├── deployment/ # Deployment-related files
│
├── Dockerfile
├── requirements.txt
└── README.md

yaml
Copy code

---

## Machine Learning Pipeline

1. Raw sales data is preprocessed and enriched with temporal features
2. The model is trained and evaluated using a train-test split
3. Each training run produces a versioned model artifact
4. Metadata is stored to ensure traceability and reproducibility
5. The latest model is automatically loaded by the API for inference

---

## API Endpoints

| Endpoint | Description |
|--------|------------|
| `/` | Health check |
| `/predict` | Single prediction |
| `/upload` | Batch prediction via CSV |
| `/upload-dataset` | Dataset ingestion and validation |
| `/model-info` | Model metadata and monitoring |

The API provides an automatically generated Swagger UI at `/docs`.

---

## Evaluation

Mean Absolute Error (MAE) is used to validate the correctness and stability of the
pipeline. Due to the limited size of the prototype dataset, evaluation metrics are
used primarily to verify system behavior rather than to optimize performance.

---

## Deployment

The application is containerized using Docker to ensure consistent execution across
environments. Docker encapsulates all dependencies, runtime configuration, and the
API server into a portable container image.

---

## Conclusion

This project demonstrates how MLOps concepts described in existing research can be
operationalized into a complete, executable system. By focusing on reproducibility,
modularity, and deployment readiness, the platform reflects real-world machine learning
engineering practices.