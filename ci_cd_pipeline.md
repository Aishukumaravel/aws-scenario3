# ⚙️ CI/CD Pipeline (GitHub Actions)

### Workflow Summary
1. On `push` to `main` branch:
   - Build Docker images for all services.
   - SSH into EC2 and pull the latest version.
   - Run `docker-compose up -d` to redeploy services.

### Sample GitHub Actions YAML
```yaml
name: Deploy to AWS EC2
on:
  push:
    branches: [ main ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Deploy over SSH
        uses: appleboy/ssh-action@master
        with:
          host: ${{ secrets.EC2_HOST }}
          username: ubuntu
          key: ${{ secrets.EC2_SSH_KEY }}
          script: |
            cd /home/ubuntu/cloud-price-ai
            git pull origin main
            sudo docker-compose up -d --build
```
