## **Cloud Learning Roadmap**

### **Phase 1 – Container Foundations**

**Goal:** Understand how to package and run applications in isolated environments.

1. **Docker Basics**

   * What is a container vs. VM
   * Docker CLI (`docker build`, `docker run`, `docker ps`, `docker logs`)
   * Writing a `Dockerfile` (base images, COPY, RUN, CMD, ENV)
   * Volumes & mounts (persisting data)
   * Multi-stage builds (smaller images)
2. **Docker Compose**

   * Multi-container apps
   * Service dependencies
   * Networking between containers
   * Environment variables in `docker-compose.yml`

---

### **Phase 2 – Container Orchestration**

**Goal:** Deploy and scale containers in production.

1. **Kubernetes (K8s)**

   * Core concepts: Pods, Deployments, Services, ConfigMaps, Secrets
   * `kubectl` CLI basics
   * Local dev with **Minikube** or **kind**
   * Deploying your first app to K8s
   * Scaling and rolling updates
2. **Helm**

   * Using charts to package Kubernetes apps
   * Values overrides for different environments

---

### **Phase 3 – Cloud Platforms**

**Goal:** Run containers in managed Cloud environments.

1. AWS ECS / EKS (Amazon Elastic Container/EKS)
2. GCP GKE (Google Kubernetes Engine)
3. Azure AKS (Azure Kubernetes Service)
4. Cloud Run / App Runner for serverless container deployment

---

### **Phase 4 – DevOps Tooling**

**Goal:** Automate builds, tests, and deployments.

1. **CI/CD Pipelines**

   * GitHub Actions, GitLab CI, Jenkins
   * Building & pushing Docker images automatically
   * Deploying to K8s from CI/CD
2. **Infrastructure as Code (IaC)**

   * Terraform (provision cloud infra)
   * Ansible (configuration management)

---

### **Phase 5 – Observability & Operations**

**Goal:** Monitor and troubleshoot Cloud apps.

1. **Logging**: ELK Stack (Elasticsearch, Logstash, Kibana)
2. **Metrics**: Prometheus + Grafana
3. **Tracing**: OpenTelemetry, Jaeger

---

### **Suggested Learning Flow**

```
Docker  →  Docker Compose  →  Kubernetes  →  Helm  →  Cloud Provider (AWS/GCP/Azure)
   →  CI/CD  →  Terraform  →  Monitoring & Logging
```


