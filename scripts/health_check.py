#!/usr/bin/env python3
"""Checks the demo service and optionally restarts a Kubernetes deployment."""
import argparse
import json
import subprocess
import sys
import urllib.request
import urllib.error

def check(url: str) -> bool:
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            payload = json.loads(response.read().decode())
            print(json.dumps(payload, indent=2))
            return response.status == 200 and payload.get("status") == "UP"
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        print(f"Health check failed: {exc}", file=sys.stderr)
        return False

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", default="http://localhost:8080/api/health")
    parser.add_argument("--restart-deployment", action="store_true",
                        help="Restart the named Kubernetes deployment when health check fails")
    parser.add_argument("--namespace", default="operations-demo")
    parser.add_argument("--deployment", default="cloud-health-service")
    args = parser.parse_args()
    if check(args.url):
        print("Service is healthy.")
        return 0
    print("Service is unhealthy.")
    if args.restart_deployment:
        # Requires kubectl configured and permission to patch deployments.
        subprocess.run(["kubectl", "rollout", "restart", f"deployment/{args.deployment}",
                        "-n", args.namespace], check=True)
        print("Restart requested. Verify rollout status and service health.")
        subprocess.run(["kubectl", "rollout", "status", f"deployment/{args.deployment}",
                        "-n", args.namespace], check=True)
    return 1

if __name__ == "__main__":
    raise SystemExit(main())
