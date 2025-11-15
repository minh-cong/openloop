# OpenLoop Research - AI Research Assistant

## Project Overview

OpenLoop Research is an AI-powered research assistant that searches the web and synthesizes comprehensive answers using an agentic workflow. The system autonomously generates search queries, performs web searches, reflects on information gaps, and synthesizes detailed answers with proper citations.

### Core Capabilities
- **Intelligent Query Generation**: Automatically creates optimized search queries from user questions
- **Web Research**: Performs real-time web searches using Tavily API
- **Self-Reflection**: Analyzes gathered information and identifies gaps
- **Answer Synthesis**: Generates comprehensive answers with citations

## Architecture

### Technology Stack

**Backend:**
- **FastAPI**: REST API server
- **LangGraph**: Agentic workflow orchestration
- **OpenAI**: LLM for reasoning and generation (default: gpt-4o-mini)
- **Tavily**: Web search API (required dependency)
- **Python 3.11+**: Core runtime

**Frontend:**
- **React 19**: UI framework
- **TypeScript**: Type-safe development
- **Vite**: Build tool and dev server
- **TailwindCSS**: Utility-first styling
- **Radix UI**: Accessible component primitives
- **react-markdown**: Markdown rendering

### Project Structure

```
openloop/
├── backend/
│   └── src/agent/
│       ├── app.py              # FastAPI server and REST endpoints
│       ├── graph.py            # LangGraph workflow definition
│       ├── state.py            # Agent state management
│       ├── prompts.py          # LLM prompts
│       ├── tools_and_schemas.py # Tool definitions and schemas
│       ├── configuration.py    # Configuration classes
│       └── utils.py            # Utility functions
├── frontend/
│   └── src/
│       ├── App.tsx             # Main application component
│       ├── components/
│       │   ├── MultiAgentInterface.tsx  # Main interface
│       │   ├── ChatMessagesView.tsx     # Chat display
│       │   ├── ActivityTimeline.tsx     # Activity log
│       │   ├── InputForm.tsx            # Query input
│       │   └── WelcomeScreen.tsx        # Welcome UI
│       └── components/ui/      # Reusable UI components
├── docker-compose.yml          # Docker orchestration
├── Dockerfile                  # Container definition
└── deploy.sh                   # Deployment script
```

## Development Workflow

### Backend Development

The backend uses a LangGraph-based agentic workflow with multiple nodes:

1. **Query Generation**: Converts user question into search queries
2. **Web Search**: Executes searches using Tavily API
3. **Reflection**: Analyzes results and determines if more research needed
4. **Synthesis**: Generates final answer with citations

**Key Files:**
- `backend/src/agent/graph.py:*` - Main workflow graph definition
- `backend/src/agent/app.py:*` - FastAPI endpoints at `/research`
- `backend/src/agent/state.py:*` - AgentState class managing workflow state

**Configuration:**
Environment variables in `backend/.env`:
```
OPENAI_API_KEY=your_openai_api_key
TAVILY_API_KEY=your_tavily_api_key  # Required
```

### Frontend Development

The frontend is a React SPA with real-time streaming support:

**Key Components:**
- `frontend/src/components/MultiAgentInterface.tsx:*` - Main interface container
- `frontend/src/components/ChatMessagesView.tsx:*` - Message rendering with markdown
- `frontend/src/components/ActivityTimeline.tsx:*` - Real-time activity updates
- `frontend/src/components/InputForm.tsx:*` - Query input and settings

**Configuration:**
- API endpoint: `http://localhost:2024` (backend)
- Dev server: `http://localhost:5173`

### Running the Project

**Development Mode:**

Backend:
```bash
cd backend
pip install -e .
# Configure .env with API keys
python -m agent.app
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

**Docker Deployment:**
```bash
./deploy.sh  # Builds and runs both services
```

Access at http://localhost:3000 (production) or http://localhost:5173 (dev)

## API Reference

### POST /research

Main research endpoint that accepts a query and returns a comprehensive answer.

**Request:**
```json
{
  "query": "Your research question here",
  "max_research_loops": 3,
  "reasoning_model": "gpt-4o-mini"
}
```

**Response:**
```json
{
  "answer": "Synthesized answer with citations...",
  "sources": [...],
  "iterations": 2
}
```

**Example Usage:**
```python
import requests

response = requests.post("http://localhost:2024/research", json={
    "query": "What are the latest developments in quantum computing?",
    "max_research_loops": 3,
    "reasoning_model": "gpt-4o-mini"
})

result = response.json()
print(result['answer'])
```

## Common Development Tasks

### Adding New Search Capabilities
1. Modify `backend/src/agent/tools_and_schemas.py:*` to add tool definitions
2. Update `backend/src/agent/graph.py:*` to incorporate new tools in workflow
3. Adjust prompts in `backend/src/agent/prompts.py:*` if needed

### Modifying the LLM Model
- Update `reasoning_model` parameter in API calls
- Supported models: Any OpenAI model (default: gpt-4o-mini)
- Configure in `backend/src/agent/configuration.py:*`

### Frontend UI Changes
- Main interface: `frontend/src/components/MultiAgentInterface.tsx:*`
- Styling: TailwindCSS classes (see `frontend/tailwind.config.js`)
- UI components: `frontend/src/components/ui/*`

### Debugging
- Backend logs: Check FastAPI console output
- Frontend: Browser DevTools console
- LangGraph tracing: Enable debug mode in graph.py

## Important Notes

### Requirements
- **Tavily API key is required** - The system cannot function without web search
- OpenAI API key required for LLM operations
- Node.js 18+ and Python 3.11+ minimum versions

### Performance Considerations
- `max_research_loops` controls iteration depth (default: 3)
- Each loop includes query generation → search → reflection
- Higher loops = more comprehensive but slower responses

### Security
- API keys should be in `.env` files (gitignored)
- Backend runs on port 2024 by default
- CORS configured for localhost development

## Testing

The system includes deployment verification scripts:
- `check-production.sh` - Validates production deployment
- `verify-deployment.sh` - Comprehensive deployment tests

## License

MIT License - See LICENSE file for details

---

**For Claude Code Users:**
When working with this codebase:
1. Backend changes typically require server restart
2. Frontend has hot-reload enabled in dev mode
3. API keys must be configured before testing
4. The LangGraph workflow is the core logic - start there for agent behavior changes
5. Citations are generated from Tavily search results
