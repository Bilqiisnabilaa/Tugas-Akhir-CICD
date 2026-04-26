# Panduan Deployment E-Commerce Application

## Prasyarat

- Docker Desktop atau Docker Engine
- OpenShift CLI (oc)
- kubectl
- GitHub account dengan repository
- OpenShift Cluster access
- Tekton Pipeline installed on OpenShift

## Step 1: Persiapan Awal

### 1.1 Clone Repository
```bash
git clone https://github.com/your-username/ecommerce-app.git
cd ecommerce-app
```

### 1.2 Setup Environment Variables
```bash
cp .env.example .env
# Edit .env dengan konfigurasi lokal
```

### 1.3 Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 2: Local Testing

### 2.1 Run Unit Tests
```bash
pytest tests/ -v --cov=src
nosetests tests/
```

### 2.2 Run Linting
```bash
flake8 src/
black src/
```

### 2.3 Run Application Locally
```bash
python src/app.py
```

Akses aplikasi di: http://localhost:5000

## Step 3: Docker Build & Push

### 3.1 Build Docker Image
```bash
docker build -t ecommerce-app:1.0.0 .
```

### 3.2 Tag Image
```bash
docker tag ecommerce-app:1.0.0 docker.io/your-username/ecommerce-app:1.0.0
```

### 3.3 Push ke Registry
```bash
docker login
docker push docker.io/your-username/ecommerce-app:1.0.0
```

## Step 4: GitHub Actions Setup

### 4.1 Create GitHub Secrets
Di GitHub Repository Settings > Secrets, tambahkan:

- `REGISTRY_USERNAME`: Docker registry username
- `REGISTRY_PASSWORD`: Docker registry password
- `OPENSHIFT_SERVER`: OpenShift server URL
- `OPENSHIFT_TOKEN`: OpenShift token

### 4.2 Verify Workflow
Setiap push ke main branch akan trigger workflow otomatis.

Lihat hasil di: GitHub > Actions > CI/CD Pipeline

## Step 5: OpenShift Deployment

### 5.1 Login ke OpenShift
```bash
oc login --server=<your-server> --token=<your-token>
```

### 5.2 Create Namespace
```bash
oc create namespace ecommerce
```

### 5.3 Apply Deployment
```bash
oc apply -f deployment/deployment.yml -n ecommerce
```

### 5.4 Verify Deployment
```bash
# Check pods
oc get pods -n ecommerce

# Check services
oc get svc -n ecommerce

# Check route
oc get route -n ecommerce
```

## Step 6: Tekton Pipeline Setup

### 6.1 Install Tekton CRDs
```bash
kubectl apply -f .tekton/tasks.yml -n ecommerce
```

### 6.2 Create PersistentVolume
```bash
oc get pvc -n ecommerce
oc describe pvc ecommerce-pvc -n ecommerce
```

### 6.3 Trigger Pipeline
```bash
# Via tkn CLI
tkn pipeline start ecommerce-cicd-pipeline -w name=shared-workspace,claimName=ecommerce-pvc -n ecommerce
```

## Step 7: Monitoring & Logging

### 7.1 Check Application Logs
```bash
oc logs -f deployment/ecommerce-app -n ecommerce
```

### 7.2 Check Pod Events
```bash
oc describe pod <pod-name> -n ecommerce
```

### 7.3 Access Application
```bash
# Get route URL
oc get route ecommerce-route -n ecommerce

# Test endpoint
curl http://ecommerce-app.apps.openshift.local/api/v1/products
```

## Step 8: Troubleshooting

### Issue: Pod tidak starting
```bash
# Check pod status
oc describe pod <pod-name> -n ecommerce
oc logs <pod-name> -n ecommerce
```

### Issue: Image pull error
```bash
# Verify image di registry
docker images
docker pull <image-url>
```

### Issue: Service tidak accessible
```bash
# Check service endpoints
oc get endpoints -n ecommerce
oc get svc -n ecommerce
```

## Step 9: Scaling & High Availability

### 9.1 Manual Scaling
```bash
oc scale deployment ecommerce-app --replicas=5 -n ecommerce
```

### 9.2 HPA Configuration
HPA sudah configured di deployment.yml dengan:
- Min replicas: 2
- Max replicas: 10
- CPU threshold: 70%
- Memory threshold: 80%

## Step 10: Cleanup

Untuk menghapus deployment:
```bash
oc delete namespace ecommerce
```

---

## Testing Endpoints

### Health Check
```bash
curl http://localhost:5000/health
```

### Get Products
```bash
curl http://localhost:5000/api/v1/products
```

### Create Order
```bash
curl -X POST http://localhost:5000/api/v1/orders \
  -H "Content-Type: application/json" \
  -d '{"product_id": 1, "quantity": 2}'
```

### Get Statistics
```bash
curl http://localhost:5000/api/v1/stats
```

---

## Reference Documentation

- [Docker Documentation](https://docs.docker.com/)
- [OpenShift Documentation](https://docs.openshift.com/)
- [Tekton Documentation](https://tekton.dev/docs/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)

---

**Last Updated**: 2024
**Version**: 1.0.0
