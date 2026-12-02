# AI Agent Tool Authorization API

A lightweight AI agent authorization system built with
Python, FastAPI, OpenAI Agents SDK, and MCP.

## Features

- Bearer token authentication
- User-delegated tool access
- Scoped permissions
- Tenant isolation
- MCP tool integration
- Audit logging
- Automated security tests

## Technology Stack

- Python
- FastAPI
- OpenAI Agents SDK
- Model Context Protocol (MCP)
- Docker Compose
- pytest

## Security Model

The API authenticates users and enforces tenant membership
and tool permissions before executing the AI agent.

Authorization is checked again before invoking the MCP tool.
The model cannot define or modify the authenticated identity.

## Quick Start

Copy `.env.example` to `.env` and configure the API key
and three unique random demonstration tokens.

```bash
docker compose up --build
```

Visit http://localhost:8000/docs

## Testing

```bash
pip install -r requirements.txt
python -m pytest -v
```

## Limitations

This educational proof of concept uses synthetic documents,
static demonstration credentials, and application audit logs.
Production deployments require an identity provider,
credential lifecycle management, and persistent audit storage.
