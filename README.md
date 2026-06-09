# Mundial 2026 Pronósticos API

API REST para gestionar pronósticos del Mundial 2026 usando FastAPI, PostgreSQL y JWT.

## Instrucciones

1. Copia `.env.example` a `.env` y ajusta las variables si es necesario.
2. Inicia los servicios con Docker Compose:

```bash
docker compose up --build
```

3. La API estará disponible en `http://localhost:8000`.
4. La documentación OpenAPI estará en `http://localhost:8000/docs`.

## Migraciones

Para crear la base de datos inicial con Alembic:

```bash
docker compose run --rm web alembic upgrade head
```

## Endpoints principales

- `POST /auth/login`
- `POST /auth/change-password`
- `POST /predictions`
- `PUT /predictions/{encounter_id}`
- `GET /predictions/me`
- `GET /predictions/{encounter_id}`
- `GET /healthz`
