# EntityLink

A Python project for entity linking and management.

## Setup

1. Create and activate virtual environment:
```bash
python3 -m venv venv-entitylink
source venv-entitylink/bin/activate  # On Unix/macOS
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Development

The project uses FastAPI for the backend API server.

To run the development server:
```bash
uvicorn fastapi:app --reload
``` 