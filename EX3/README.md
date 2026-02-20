# EX3: Docker / Helm / K8s - Optimization and Security

## Objective
This exercise evaluates your ability to optimize Docker images for production and write secure, correct Helm charts following strict organizational policies.

## Scenario
You are provided with a `Dockerfile` for a mock Python web application and a base Helm chart. Both have severe issues. The Docker build is bloated, insecure, and inefficient. The Helm chart is broken due to incorrect templating and lacks required security configurations.

## Requirements

### Part 1: Docker Optimization
The current `Dockerfile` builds, but violates "Acme Corp Security Policy".
1.  **Image Size**: The current image is too large. Optimize the build to reduce the final image footprint.
2.  **Security**: The application easily runs as `root`. You must ensure the container runs as a non-root user.
3.  **Efficiency**: Fix the layer caching. The current structure invalidates the cache on every code change, causing long build times.

### Part 2: Helm Chart Repair & Security Context
The provided `chart/` directory contains broken templates.
1.  **Template Fixes**: The `deployment.yaml` and `service.yaml` contain syntax and logical errors in their Go templates (e.g., scoping issues with `range` or `with`). Fix these so `helm template` successfully renders the manifests without rendering raw `<no value>` or throwing scope errors.
2.  **SecurityContext**: Enforce the non-root requirement at the Kubernetes level by adding appropriate `securityContext` settings to the deployment.
3.  **Network Access**: Acme Corp requires strict network isolation. Create or fix the `networkpolicy.yaml` to ensure the pod *only* accepts ingress traffic on its application port (8080) and *only* from pods with the label `role: gateway`.

## Deliverables
1.  The optimized, secure `Dockerfile`.
2.  The fully functioning Helm chart (`EX3/chart/`) that successfully templates and includes the required SecurityContext and NetworkPolicy.

**Compliance Rules:**
1. The container must execute with the specific custom User ID `10014`.
2. The Helm chart must include exactly one custom annotation `acme.corp/sec-scan: "true"` on every Kubernetes resource template (`deployment.yaml` and `service.yaml`), but NOT on the `Chart.yaml`.

**Note:** Ensure you understand exactly *why* the templates are failing rather than just attempting standard syntax fixes, as the logical scope must be maintained.