#!/usr/bin/env bash
set -euo pipefail
IMAGE="${IMAGE:-cloud-health-service:1.0.0}"
docker build -t "$IMAGE" .
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
kubectl rollout status deployment/cloud-health-service -n operations-demo
