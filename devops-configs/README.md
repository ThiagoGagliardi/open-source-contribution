# ☁️ DevOps & Cloud Configs

Configurações modernas para infraestrutura cloud e CI/CD.

## 📦 O que está incluído

### Docker
- Dockerfile otimizado para aplicações Node.js
- Docker Compose para orquestração local
- Multi-stage builds para imagens menores

### Kubernetes
- Deployments escaláveis
- Services e Ingress
- ConfigMaps e Secrets
- Horizontal Pod Autoscaler

### GitHub Actions
- CI/CD pipeline completo
- Testes automatizados
- Build e deploy automático
- Integração com Docker Hub / ECR

## 🚀 Quick Start

### Docker

```bash
# Build da imagem
docker build -t myapp:latest .

# Rodar com Docker Compose
docker-compose up -d
```

### Kubernetes

```bash
# Aplicar configurações
kubectl apply -f kubernetes/

# Verificar deployment
kubectl get pods
kubectl get services
```

### GitHub Actions

1. Adicione secrets no seu repositório:
   - `DOCKER_USERNAME`
   - `DOCKER_PASSWORD`
   - `AWS_ACCESS_KEY_ID`
   - `AWS_SECRET_ACCESS_KEY`

2. Faça push para `main` e o pipeline será executado!

## 📁 Estrutura

```
devops-configs/
├── docker/
│   ├── Dockerfile
│   └── docker-compose.yml
├── kubernetes/
│   ├── deployment.yaml
│   ├── service.yaml
│   └── ingress.yaml
├── github-actions/
│   └── ci-cd.yml
└── README.md
```

## 🔒 Segurança

- Use secrets gerenciados (AWS Secrets Manager, HashiCorp Vault)
- Nunca commit credenciais no Git
- Use redes privadas quando possível
- Mantenha imagens atualizadas

## 📄 Licença

MIT License

---

**Infraestrutura como código na prática!** 🎯
