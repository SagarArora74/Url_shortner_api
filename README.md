# URL Shortener API

A simple URL Shortener REST API built using FastAPI and PostgreSQL.

The API accepts a long URL, generates a unique short code, stores the URL mapping in PostgreSQL, and redirects users from the shortened URL to the original URL.

## Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Pydantic
- Uvicorn
- psycopg2
- python-dotenv

## Features

- Create shortened URLs
- Generate unique short codes
- Store URL mappings in PostgreSQL
- Redirect shortened URLs to their original URLs
- Validate input URLs
- Return a 404 error for non-existent short codes
- Interactive API documentation using FastAPI Swagger UI

## Project Structure

```text
url-shortener/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── schemas.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md

## Database

The project uses PostgreSQL with a database named:

```text
url_shortener
```

The application automatically creates the required `urls` table using SQLAlchemy.

The table contains:

| Column | Description |
|---|---|
| id | Unique identifier |
| original_url | Original long URL |
| short_code | Generated unique short code |
| created_at | URL creation timestamp |

## Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/url_shortener
BASE_URL=http://localhost:8000
```

Replace `username` and `password` with the PostgreSQL credentials configured on your system.

Do not share the `.env` file because it contains database credentials.

## Installation

### 1. Create a virtual environment

On Windows:

```bash
python -m venv venv
```

### 2. Activate the virtual environment

For Git Bash:

```bash
source venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

Start the FastAPI server using:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation is available at:

```text
http://localhost:8000/docs
```

## API Endpoints

### 1. GET `/`

Returns a message confirming that the API is running.

Example:

```http
GET /
```

Response:

```json
{
  "message": "URL Shortener API is running"
}
```

### 2. POST `/shorten`

Creates a shortened URL.

Request:

```http
POST /shorten
```

Request body:

```json
{
  "long_url": "https://www.google.com"
}
```

Example response:

```json
{
  "original_url": "https://www.google.com",
  "short_code": "Wo3rfe",
  "short_url": "http://localhost:8000/Wo3rfe"
}
```

The generated short code is stored along with the original URL in PostgreSQL.

### 3. GET `/{short_code}`

Redirects the user to the original URL associated with the supplied short code.

Example:

```http
GET /Wo3rfe
```

If the short code exists, the API redirects the request to the corresponding original URL.

If the short code does not exist, the API returns:

```json
{
  "detail": "Short URL not found"
}
```

with HTTP status code `404`.

## Testing

The API can be tested using FastAPI's built-in Swagger UI:

```text
http://localhost:8000/docs
```

The following functionality was tested:

1. Creating a shortened URL using `POST /shorten`.
2. Storing the URL mapping in PostgreSQL.
3. Opening the generated short URL and verifying redirection.
4. Testing a non-existent short code and verifying the `404` response.

## Design Approach

The application uses SQLAlchemy to communicate with PostgreSQL and Pydantic models to validate API input and structure responses.

When a URL is submitted to `/shorten`, the application generates a random short code and checks the database to ensure that the generated code is unique before storing the mapping.

When a shortened URL is requested, the application searches PostgreSQL using the short code. If a matching record is found, the API returns an HTTP redirect to the original URL.

## Future Improvements

Possible improvements for a production version include:

- URL expiration
- Click analytics
- Rate limiting
- Custom short codes
- Authentication
- Database migrations using Alembic
- Docker-based deployment