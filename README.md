# AI Application Monorepo

A full-stack AI application monorepo built with Nx, featuring Next.js frontend, FastAPI backend, Airflow-based RAG pipeline, and comprehensive AI/ML tooling.

## Architecture

This monorepo is organized into apps and libs:

### Apps

- **web** (`apps/web`) - Next.js 14+ application with App Router for frontend/full-stack development
- **fastapi-backend** (`apps/fastapi-backend`) - FastAPI backend for AI services and API endpoints
- **rag-pipeline** (`apps/rag-pipeline`) - Apache Airflow pipeline for RAG (Retrieval-Augmented Generation) workflows

### Libs

- **python-shared** (`libs/python/shared`) - Shared Python utilities including:
  - FastMCP server integration
  - LangChain and LangGraph utilities
  - Common AI/ML helpers

## Tech Stack

### Frontend
- Next.js 14+ with App Router
- React
- TypeScript

### Backend
- FastAPI (Python)
- PostgreSQL with pgvector
- Redis for caching

### AI/ML Tools
- LangChain for LLM orchestration
- LangGraph for agent workflows
- FastMCP for Model Context Protocol
- Apache Airflow for data pipelines
- ChromaDB for vector storage

### Infrastructure
- Docker & Docker Compose
- Nx for monorepo management

## Getting Started

### Prerequisites

- Node.js 20+
- Python 3.11+
- Docker & Docker Compose (for containerized setup)

### Installation

1. Clone the repository:
```bash
git clone <your-repo-url>
cd ai-nx-template
```

2. Install JavaScript dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys and configuration
```

4. Set up Python environments with Poetry (optional, if not using Docker):
```bash
# Install Poetry if you haven't already
curl -sSL https://install.python-poetry.org | python3 -

# Install app-specific dependencies
poetry -C apps/fastapi-backend install
poetry -C apps/rag-pipeline install
poetry -C libs/python/shared install

# Or use Nx to install all Python projects
npx nx run-many -t install -p fastapi-backend rag-pipeline python-shared
```

**Note**: Python 3.11+ is required for all Python projects.

### Running with Docker (Recommended)

Start all services with Docker Compose:

```bash
docker-compose up -d
```

Services will be available at:
- Next.js Frontend: http://localhost:3000
- FastAPI Backend: http://localhost:8000
- Airflow Web UI: http://localhost:8080
- ChromaDB: http://localhost:8001
- PostgreSQL: localhost:5432
- Redis: localhost:6379

### Running Locally with Nx

#### Next.js Frontend
```bash
npx nx serve web
```

#### FastAPI Backend
```bash
npx nx serve fastapi-backend
```

#### Airflow Pipeline
```bash
# Initialize Airflow database
npx nx airflow-init rag-pipeline

# Start webserver
npx nx airflow-webserver rag-pipeline

# Start scheduler (in another terminal)
npx nx airflow-scheduler rag-pipeline
```

## Project Structure

```
.
├── apps/
│   ├── web/                    # Next.js frontend
│   │   ├── src/
│   │   │   ├── app/           # App router pages
│   │   │   └── ...
│   │   ├── Dockerfile
│   │   └── project.json
│   │
│   ├── fastapi-backend/       # FastAPI backend
│   │   ├── app/
│   │   │   └── main.py
│   │   ├── requirements.txt
│   │   ├── Dockerfile
│   │   └── project.json
│   │
│   └── rag-pipeline/          # Airflow RAG pipeline
│       ├── dags/
│       ├── plugins/
│       ├── requirements.txt
│       ├── Dockerfile
│       └── project.json
│
├── libs/
│   └── python/
│       └── shared/            # Shared Python utilities
│           ├── mcp/           # FastMCP integration
│           ├── langchain_utils/  # LangChain helpers
│           ├── requirements.txt
│           └── project.json
│
├── docker-compose.yml         # Multi-service orchestration
├── nx.json                    # Nx workspace configuration
├── package.json
├── pyproject.toml            # Python project configuration
└── README.md
```

## Development Workflow

### View Project Graph
```bash
npx nx graph
```

### Run Tasks
```bash
# Run any target for a project
npx nx <target> <project-name>

# Examples:
npx nx serve web
npx nx serve fastapi-backend
npx nx install fastapi-backend
npx nx docker-build fastapi-backend
```

### Adding New Features

1. **Add Next.js features**: Modify `apps/web/src/app`
2. **Add API endpoints**: Add routes to `apps/fastapi-backend/app`
3. **Add Airflow DAGs**: Create new DAGs in `apps/rag-pipeline/dags`
4. **Add shared utilities**: Add to `libs/python/shared`

### Code Quality

Python projects use Poetry for dependency management. You can run linting and formatting using Nx:

```bash
# Format all Python projects
npx nx run-many -t format -p fastapi-backend rag-pipeline python-shared

# Lint all Python projects
npx nx run-many -t lint -p fastapi-backend rag-pipeline python-shared

# Test all Python projects
npx nx run-many -t test -p fastapi-backend rag-pipeline python-shared
```

Or run directly with Poetry in a specific project:

```bash
# Format
poetry -C apps/fastapi-backend run black . && poetry -C apps/fastapi-backend run isort .

# Lint
poetry -C apps/fastapi-backend run ruff check .

# Test
poetry -C apps/fastapi-backend run pytest
```

## Future Enhancements

This template is designed to scale with your AI application needs:

- Add LangGraph workflows for complex agent behaviors
- Integrate additional vector databases (Pinecone, Weaviate, etc.)
- Add model training pipelines
- Implement monitoring and observability
- Add CI/CD workflows
- Scale with Kubernetes

## Contributing

1. Create a feature branch
2. Make your changes
3. Test locally
4. Submit a pull request

## License

MIT

## Resources

- [Nx Documentation](https://nx.dev)
- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [Apache Airflow Documentation](https://airflow.apache.org/docs)
- [LangChain Documentation](https://python.langchain.com)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph)
