# Kubernetes Homework

## Overview

This project demonstrates Kubernetes deployment using k3s, Helm, Nginx and CloudNativePG.

## Architecture

- k3s Kubernetes cluster running on Ubuntu.
- Nginx web application deployed with 2 replicas.
- ConfigMap provides custom HTML content.
- NodePort Service exposes the web application.
- CloudNativePG operator installed using Helm.
- PostgreSQL cluster configured with 2 instances.
- Persistent storage provisioned for PostgreSQL.

## Components

| Component | Configuration |
|---|---|
| Kubernetes | k3s |
| Web server | Nginx Alpine |
| Web replicas | 2 |
| Service | NodePort 31159 |
| Database operator | CloudNativePG |
| PostgreSQL instances | 2 |
| Storage per instance | 1Gi |
| Package manager | Helm |

## Deploy the web application

```bash
kubectl apply -f web-content-configmap.yaml
kubectl apply -f web-app-deployment.yaml
kubectl apply -f web-app-service.yaml
```

## Deploy PostgreSQL

Install the CloudNativePG operator using Helm first, then run:

```bash
kubectl apply -f postgres-cluster.yaml
```

## Verify the deployment

```bash
kubectl get pods -A
kubectl get deployments
kubectl get services
kubectl get clusters.postgresql.cnpg.io
kubectl get pvc
```

## Access the web application

http://192.168.252.4:31159

## Notes

Both PostgreSQL instances run on the same Kubernetes node. Persistent storage uses the local-path storage class.
