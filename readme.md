<<<<<<< readme.md
# CHUTT API

Django REST API with PostGIS for managing building data in Marseille.

## Quick Start

1. **Clone and setup**:
```bash
git clone <repository-url>
cd chutt
cp .env.example .env
```

2. **Start services**:
```bash
docker-compose up -d
```

3. **Access**:
- API: http://localhost:8000
- Swagger Docs: http://localhost:8000/api/docs/swagger/
- PgAdmin: http://localhost:8881

## Documentation

See [Documentation.md](./Documentation.md) for complete documentation including:
- Full installation guide
- API endpoints and usage
- Database configuration
- Development workflow
- Security best practices

## Environment Variables

Copy `.env.example` to `.env` and configure:
- Database credentials
- Django secret key
- Debug mode
- Allowed hosts

See [Documentation.md](./Documentation.md#environment-variables) for details.

## Tech Stack

- Django 5.0 + Django REST Framework
- PostGIS (PostgreSQL + spatial extensions)
- Docker & Docker Compose
- Vector Tiles (MVT)

## Project Structure

```
chutt/
├── api/                   # Main API (MVT, building data)
├── chuttable_crud/        # Chuttable CRUD operations
├── chutt_project/         # Django settings
├── data/                  # Building geometry data
└── docker-compose.yml     # Services configuration
```

## License

[Add license]
=======
* inspect file using OGR
 *** docker compose exec chutt_web python manage.py ogrinspect data/ton_fichier.geojson nom_modele --srid=4326 --mapping --multi

