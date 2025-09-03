# Site Network Sniffer

A tool for analyzing and profiling network traffic to identify websites, services, authentication mechanisms, and potential security risks.

## Features

- Ingest network traffic data
- Analyze and profile websites and services
- Identify authentication mechanisms
- Detect third-party integrations
- Assess performance metrics
- Generate comprehensive reports

## Installation

Follow the setup guide in `docs/setup.md` for detailed installation instructions.

## Usage

1. Start the API server:
   ```bash
   python run_server.py
   ```
   
   Or alternatively:
   ```bash
   uvicorn src.modules.core.main.main:app --host 0.0.0.0 --port 8000
   ```

2. Ingest network data through the API endpoints
3. Build profiles and generate summaries

## API Endpoints

- `POST /ingest` - Ingest network data
- `POST /build_profile` - Build a profile from ingested data
- `GET /profile` - Retrieve the built profile
- `GET /summary` - Retrieve the summary
- `GET /status` - Check agent status

## Documentation

API documentation is available at:
- `/docs` - Swagger UI
- `/redoc` - ReDoc

## Development

To set up the development environment:

1. Install dependencies:
   ```bash
   poetry install
   ```

2. Activate the virtual environment:
   ```bash
   poetry shell
   ```

3. Run the server:
   ```bash
   python run_server.py
   ```

## License

MIT