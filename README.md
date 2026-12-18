# Cloud Infrastructure Monitoring & Automated Recovery

A portfolio project demonstrating a Java 17 / Spring Boot service, health endpoints, Docker packaging, Kubernetes probes and autoscaling, plus a Python health-check/remediation script. It can be deployed to a local Kubernetes cluster (Docker Desktop, minikube, or kind) and adapted for AKS/EKS.

## Architecture
- Spring Boot API exposes `/api/health` and `/actuator/health`.
- Docker packages the service.
- Kubernetes Deployment runs two replicas with readiness/liveness probes and resource requests/limits.
- HPA scales replicas based on CPU (requires metrics-server).
- Python script checks health and can request a Kubernetes rollout restart.
- `azure/rbac-example.md` shows a least-privilege Azure RBAC example.

## Run with Docker
```bash
docker compose up --build
```
Test:
```bash
curl http://localhost:8080/api/health
curl http://localhost:8080/actuator/health
```
Simulate dependency degradation:
```bash
curl -X POST "http://localhost:8080/api/demo/dependency?available=false"
curl -i http://localhost:8080/api/health
```
Restore:
```bash
curl -X POST "http://localhost:8080/api/demo/dependency?available=true"
```

## Deploy to local Kubernetes
Build the image in the same Docker environment used by your cluster:
```bash
docker build -t cloud-health-service:1.0.0 .
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/
kubectl get pods -n operations-demo
kubectl port-forward service/cloud-health-service 8080:80 -n operations-demo
```
In another terminal:
```bash
python scripts/health_check.py
```
To allow the script to restart the deployment after an unhealthy response:
```bash
python scripts/health_check.py --restart-deployment
```
This requires `kubectl` context and RBAC permissions to get and patch the deployment. The demo endpoint is in-memory and is reset when the pod restarts.

## AKS / EKS adaptation
Push the image to Azure Container Registry or Amazon ECR, update `image` in `k8s/deployment.yaml` to the registry-qualified image, authenticate your cluster to the registry, then apply the manifests. Configure cloud monitoring through the provider's supported agent/add-on and alerting service.

## Important safety notes
- `/api/demo/dependency` is intentionally unauthenticated for local fault simulation. Remove or secure it before exposing the app.
- The Python restart action changes cluster state. Run it only in a test cluster and with least-privilege permissions.
- Kubernetes liveness/readiness probes demonstrate automated health management; the script's restart is an explicit operator action, not an autonomous production controller.
- This is a learning project, not a complete production-grade recovery platform. Add authentication, secrets management, tests, CI/CD, audit logging, and environment-specific policies before production use.
