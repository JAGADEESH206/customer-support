# SupportMind AI – Customer Support Agent with Memory-Augmented Troubleshooting

An AI-powered customer support agent that uses Hindsight for persistent memory, enabling personalized, context-aware assistance that improves over time.

## Architecture

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│   Customer UI   │────▶│  FastAPI Backend│────▶│  Groq/LLM API   │
│  (React/TS)     │     │   (Python)      │     │                 │
└─────────────────┘     └─────────────────┘     └─────────────────┘
                                │
                                ▼
                         ┌─────────────────┐
                         │   Hindsight     │
                         │   Memory        │
                         │ (Vectorize)     │
                         └─────────────────┘
```

## Key Features

- **Memory-Augmented Support**: Remembers customer history, preferences, and past issues
- **Multi-Agent System**: Support agent handles routine queries, troubleshooting dives deep
- **Real-time Ticket Management**: Automatic ticket creation and status tracking
- **Analytics Dashboard**: Track resolution rates, customer satisfaction, and team performance

## Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- Hindsight instance (see setup guide)
- Groq API key

### Backend Setup
```bash
cd backend
pip install -r requirements.txt
cp .env.example .env
# Configure variables including HINTSIGHT_API_KEY and GROQ_API_KEY
uvicorn app.main:app --reload
```

### Frontend Setup
```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

## Tech Stack

| Layer | Technology |
|-------|------------|
| Frontend | React + Vite + TypeScript + Tailwind CSS |
| Backend | Python + FastAPI |
| LLM | Groq API (qwen/qwen3-32b) |
| Memory | Hindsight (Vectorize) |
| Database | PostgreSQL (Supabase) |
| Auth | JWT |

## Project Structure

See detailed folder structure in the project repository.

## Development

```bash
# Start both services
npm run dev:backend    # Starts FastAPI
npm run dev:frontend   # Starts React dev server
```

## License

MIT