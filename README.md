# iZero Print Module

Printing service of iZero. The caller sends the data of a document, the
service validates it, fills the template and returns a PDF.

## Running

Copy `.env.dist` to `.env` and fill in the Postgres connection.

```powershell
docker build -t izero-print-module .
docker run --env-file .env -p 8000:8000 izero-print-module
```

## Endpoints (Available documents)

- Swagger: `localhost:8000/docs`

