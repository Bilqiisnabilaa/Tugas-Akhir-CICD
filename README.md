# Aplikasi E-Commerce Microservice - Proyek CI/CD

## Deskripsi Proyek

Proyek ini merupakan aplikasi e-commerce berbasis microservice yang mengimplementasikan pipeline CI/CD lengkap menggunakan:
- **GitHub Actions** untuk automated testing dan deployment
- **Tekton** untuk orchestration tugas-tugas CI/CD
- **OpenShift** untuk container orchestration dan deployment
- **Python** sebagai bahasa pemrograman utama

## Fitur Aplikasi

- **Product Service**: API untuk mengelola produk
- **Order Service**: API untuk mengelola pesanan
- **Payment Service**: API untuk memproses pembayaran
- **User Service**: API untuk manajemen pengguna

## Teknologi yang Digunakan

- Python 3.9+
- Flask/FastAPI untuk REST API
- PostgreSQL untuk database
- Docker untuk containerization
- Kubernetes/OpenShift untuk orchestration
- GitHub Actions untuk CI/CD
- Tekton untuk task orchestration

## Struktur Proyek

```
├── src/                       # Source code aplikasi
│   ├── app.py               # Main application
│   ├── services/            # Business logic services
│   ├── routes/              # API routes
│   └── models/              # Data models
├── tests/                   # Unit dan integration tests
├── .github/
│   └── workflows/           # GitHub Actions workflows
├── .tekton/
│   └── tasks.yml           # Tekton tasks
├── deployment/              # Kubernetes manifests
├── Dockerfile              # Docker configuration
├── requirements.txt        # Python dependencies
├── pytest.ini             # Pytest configuration
└── setup.py              # Project setup
```

## Quick Start

### Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python src/app.py

# Run tests
pytest tests/
```

### Docker Build

```bash
docker build -t e-commerce-service:latest .
docker run -p 5000:5000 e-commerce-service:latest
```

## CI/CD Pipeline

### GitHub Actions Workflow
- Lint code dengan flake8
- Run unit tests dengan nose
- Build Docker image
- Push ke registry

### Tekton Pipeline
- Fetch source code
- Run linting
- Run tests
- Build image
- Deploy ke OpenShift

## Testing

Unit tests menggunakan pytest dan nose. Jalankan dengan:

```bash
pytest tests/
nosetests
```

## Deployment

Aplikasi dideploy otomatis ke OpenShift cluster setelah semua tests lulus.

## Konfigurasi Environment

Lihat `.env.example` untuk konfigurasi environment variables yang diperlukan.

## Tim Pengembang

- CI/CD Implementation Course - Coursera
- Date: 2024
- Platform: OpenShift Container Platform

## License

MIT License

## Support

Untuk pertanyaan atau issue, silakan buat issue di repository ini.

---

**Status**: Proyek dalam tahap active development dengan CI/CD pipeline production-ready.
