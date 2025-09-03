# Setup Guide

This guide will help you install, set up, and run the Site Network Sniffer API server.

## Prerequisites

- Python 3.11 or higher
- pip (Python package installer)
- Poetry (Python dependency management tool)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd brain
   ```

2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```

3. Activate the virtual environment:
   ```bash
   poetry shell
   ```

## Running the API Server
You can run the API server in two ways:

### Method 1: Using the run_server.py script (Recommended)
```bash
python run_server.py
```

### Method 2: Using uvicorn directly
```bash
uvicorn src.modules.core.main.main:app --host 0.0.0.0 --port 8000 --reload
```

For production, run without the --reload flag:
```bash
uvicorn src.modules.core.main.main:app --host 0.0.0.0 --port 8000
```

The API server will be running at `http://localhost:8000`.

## API Endpoints

Once the server is running, you can access the following endpoints:

- `GET /status` - Check the status of the agent brain (number of events, profile status)
- `POST /ingest` - Ingest network data (send data as plain text in the request body)
- `POST /build_profile` - Build a profile from the ingested data
- `GET /profile` - Retrieve the built profile (returns JSON)
- `GET /summary` - Retrieve the summary (returns Markdown)

You can also access the automatically generated API documentation:
- `GET /docs` - Swagger UI documentation
- `GET /redoc` - ReDoc documentation

## Example Usage

1. Ingest data:
   ```bash
   curl -X POST "http://localhost:8000/ingest" -H "Content-Type: text/plain" -d "your network data here"
   ```

2. Build profile:
   ```bash
   curl -X POST "http://localhost:8000/build_profile"
   ```

3. Get profile:
   ```bash
   curl -X GET "http://localhost:8000/profile"
   ```

4. Get summary:
   ```bash
   curl -X GET "http://localhost:8000/summary"
   ```

## Development

To run tests (if any are implemented):
```bash
poetry run pytest
```

To check the project dependencies:
```bash
poetry show
```

To add a new dependency:
```bash
poetry add package-name
```

To update dependencies:
```bash
poetry update
```

## Project Structure

The project follows this structure:
```
src/
├── __init__.py
└── modules/
    ├── __init__.py
    └── core/
        ├── derive/
        ├── ingest/
        ├── main/
        ├── models/
        ├── output/
        ├── service/
        └── utils/
```

The main entry point is `src/modules/core/main/main.py` which contains the FastAPI application.

## Troubleshooting

- If you encounter import errors, make sure you're running the commands from the project root directory.
- If the server fails to start, check that the required ports are available.
- If you're having dependency issues, try running `poetry install` again or `poetry update`.