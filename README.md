# iZero Print Module

Printing service of iZero. The caller sends the data of a document, the
service validates it, fills the template and returns a PDF.

## Running

Copy `.env.dist` to `.env` and fill in the values. Docker Compose starts
Postgres together with the service; the service waits until the database
accepts connections, then runs the migrations and the seed.

```powershell
docker compose up -d --build   # start Postgres + service
docker compose down            # stop service
```

## Endpoints (Available documents)

- Swagger: `localhost:8000/docs`

