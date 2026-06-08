# SGTA — Sistema de Gerenciamento de Receitas Cervejeiras

API REST para cadastro de receitas de cerveja artesanal com estilos, maltes, lúpulos e fermentos.

**Stack:** Python 3.12 · Django 5.2 · Django REST Framework · PostgreSQL 16 · Docker

---

## Pré-requisitos

- [Docker](https://docs.docker.com/get-docker/) instalado
---


### 1. Clone o repositório

```bash
git clone https://github.com/matheusbaltar/brewreceita.git
cd Brewreceita
```

### 2. Crie o arquivo `.env`

Copie o arquivo de exemplo e ajuste as variáveis:

```bash
cp .env.example .env
```

Abra o `.env` e edite conforme necessário:

```env
# Django
SECRET_KEY= chave
DEBUG=True

# Banco de dados
POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

### Subir os containers

```bash
docker-compose -f docker-composer.yml up --build
```

Na primeira execução o Docker vai:
1. Buildar a imagem do backend
2. Subir o container do PostgreSQL
3. Aguardar o banco estar pronto (healthcheck)
4. Rodar as migrations automaticamente
5. Iniciar o servidor Django em `http://localhost:8000`


```bash
docker-compose -f docker-composer.yml exec web python manage.py createsuperuser
```

### Acessar o admin Django

```
http://localhost:8000/admin/
```

### Acessar a API navegável

```
http://localhost:8000/api/
```

### Exemplo — criar estilo

```bash
curl -X POST http://localhost:8000/api/estilos/ \
  -H "Content-Type: application/json" \
  -d '{"nome": "American IPA", "descricao": "Lupulada e aromática"}'
```

### Exemplo — criar receita

```bash
curl -X POST http://localhost:8000/api/receitas/ \
  -H "Content-Type: application/json" \
  -d '{
    "nome": "IPA do Matheus",
    "ibu": 55,
    "abv": 6.2,
    "malte": "Pale Ale, Crystal",
    "lupulo": "Cascade",
    "fermento": "ALE",
    "estilo": 1
  }'
```

## Estrutura do projeto

```
Brewreceita/
├── backend/
│   ├── config/          
│   ├── estilos/         
│   ├── receitas/        
│   ├── manage.py
│   ├── requirements.txt
│   └── Dockerfile
├── .env.example         
├── .env                 
├── .gitignore
├── docker-composer.yml
└── README.md
```
