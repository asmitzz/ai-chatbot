# AgenticAI POC - Intelligent Global Search System

A comprehensive AI-powered application that combines a **React frontend** with a **FastAPI backend** and **LangChain agentic AI** for intelligent data retrieval and natural language interaction with order and project management systems.

## 🚀 Features

### **AI Agent Capabilities**
- **Azure OpenAI Integration** - Powered by GPT-4 for intelligent query processing
- **Tool-Based Architecture** - Custom GraphQL tools for orders and projects
- **Natural Language Processing** - Convert user queries to structured GraphQL queries
- **Rich Text Responses** - Markdown-formatted, human-readable outputs
- **Single Tool Call Optimization** - Efficient query execution with recursion management

### **Frontend (React)**
- **Modern Chat Interface** - Clean, responsive design
- **Rich Text Display** - Markdown rendering with syntax highlighting
- **Real-time Communication** - Instant responses from AI agent
- **Error Handling** - Graceful error display and user feedback
- **Loading States** - Visual indicators for better UX

### **Backend (FastAPI)**
- **RESTful API** - Clean endpoints for AI agent interaction
- **CORS Support** - Cross-origin requests enabled
- **Environment Configuration** - Secure credential management
- **Comprehensive Logging** - Detailed request/response tracking
- **Error Handling** - Robust exception management

### **Data Integration**
- **GraphQL API Integration** - Direct connection to order/project systems
- **Flexible Query Generation** - Dynamic GraphQL query construction
- **Data Formatting** - Convert raw data to user-friendly format
- **Authentication** - Secure API token management

## 🏗️ Architecture

```
┌─────────────────┐    HTTP/REST    ┌─────────────────┐    GraphQL    ┌─────────────────┐
│   React Client  │ ───────────────▶│  FastAPI Server │ ─────────────▶│   GraphQL API   │
│   (Port 4000)   │                 │   (Port 8000)   │               │  (External)     │
│                 │                 │                 │               │                 │
│ • Chat UI       │                 │ • AI Agent      │               │ • Orders Data   │
│ • Markdown      │                 │ • Tool Calling  │               │ • Projects Data │
│ • Rich Text     │                 │ • Azure OpenAI  │               │ • Authentication│
└─────────────────┘                 └─────────────────┘               └─────────────────┘
```

## 📁 Project Structure

```
AgenticAIPoc/
├── 🎨 client/                    # React Frontend Application
│   ├── public/                   # Static assets
│   ├── src/
│   │   ├── App.js               # Main chat interface
│   │   ├── App.css              # Styling with markdown support
│   │   └── index.js             # React entry point
│   ├── package.json             # Node.js dependencies
│   └── yarn.lock                # Dependency lock file
│
├── ⚙️ src/                       # Python Backend Application
│   ├── 🤖 ai_agent.py           # Main AI agent with Azure OpenAI
│   ├── 🚀 main.py               # FastAPI application entry point
│   │
│   ├── 📋 models/               # Data models
│   │   └── ask_request_state.py # Request/response schemas
│   │
│   ├── 🛣️ routes/               # API endpoints
│   │   └── ask.py               # /ask endpoint for AI queries
│   │
│   ├── 🔧 services/             # Business logic layer
│   │   ├── order_service.py     # Order data processing
│   │   └── project_service.py   # Project data processing
│   │
│   ├── 🛠️ tools/                # AI Agent Tools
│   │   ├── get_orders.py        # Order retrieval tool
│   │   ├── get_projects.py      # Project retrieval tool
│   │   └── __init__.py          # Tool exports
│   │
│   └── 🔍 utils/                # Utility functions
│       └── logger.py            # Colored logging configuration
│
├── 🔐 .env                      # Environment variables (secure)
├── 📝 .env.example              # Environment template
├── 📋 requirements.txt          # Python dependencies
└── 📖 README.md                 # This documentation
```

## 🔧 Technology Stack

### **Backend**
- **Python 3.8+** - Core language
- **FastAPI** - Modern, fast web framework
- **LangChain** - AI agent framework
- **LangGraph** - Agent orchestration
- **Azure OpenAI** - Language model provider
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### **Frontend**
- **React 19** - UI framework
- **ReactMarkdown** - Rich text rendering
- **CSS3** - Modern styling
- **JavaScript ES6+** - Modern JavaScript

### **AI & Data**
- **GPT-4** - Language model
- **GraphQL** - API query language
- **Structured Tools** - Custom AI tools
- **Markdown** - Rich text formatting

## 🚀 Quick Start

### **Prerequisites**
- Python 3.8+
- Node.js 16+
- Yarn or npm
- Valid Azure OpenAI API key
- GraphQL API access credentials

### **1. Backend Setup**
```bash
# Clone and navigate to project
git clone <repo-url>
cd AgenticAIPoc

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your credentials
```

### **2. Frontend Setup**
```bash
# Navigate to client directory
cd client

# Install dependencies
yarn install
# or: npm install

# Start development server
yarn start
# or: npm start
```

### **3. Start the Application**

**Terminal 1 - Backend:**
```bash
cd AgenticAIPoc
python -m uvicorn src.main:app --reload --port 8000
```

**Terminal 2 - Frontend:**
```bash
cd AgenticAIPoc/client
yarn start
```

**Access the application:**
- Frontend: http://localhost:4000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## 🔑 Environment Configuration

Create a `.env` file with the following variables:

```env
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_azure_openai_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
AZURE_OPENAI_API_DEPLOYMENT_NAME=gpt-4

# Optional: Search capabilities
TAVILY_API_KEY=your_tavily_search_key
```

## 📡 API Endpoints

| Method | Endpoint | Description | Request Body |
|--------|----------|-------------|--------------|
| `GET` | `/health` | Health check | None |
| `POST` | `/ask` | AI agent query | `AskRequestState` |

### **Ask Endpoint Schema:**
```json
{
  "model_name": "gpt-4",
  "query": "Find orders with status OPEN",
  "system_prompt": "Act as an AI assistant",
  "allow_search": false,
  "thread_id": null
}
```

## 🤖 AI Agent Tools

### **get_orders Tool**
- **Purpose**: Retrieve order information from GraphQL API
- **Input**: Variables object with search parameters
- **Output**: Formatted order details with status, addresses, dates
- **Features**: Custom queries, minimal field selection, human-readable responses

### **get_projects Tool**
- **Purpose**: Retrieve project information from GraphQL API  
- **Input**: Variables object with search parameters
- **Output**: Formatted project details with names, clients, status
- **Features**: Custom queries, minimal field selection, human-readable responses

## 💬 Example Queries

### **Order Queries**
```
✅ "Find 3 latest orders with status OPEN"
✅ "Get the address for order ENP8726423"
✅ "What's the status of order END6527461?"
✅ "Show me orders from Los Angeles county"
✅ "Find orders closing this month"
```

### **Project Queries**
```
✅ "List all open projects"
✅ "Find projects for client ABC Corporation"
✅ "Show me project details for group number GRP-001"
✅ "What projects are in CANCELLED status?"
✅ "Find the newest projects"
```

## 🎨 Rich Text Features

The application supports markdown formatting for enhanced readability:

- **📋 Headers** - Section organization
- **🔸 Bold text** - Important information highlighting
- **📝 Lists** - Organized data presentation
- **💻 Code blocks** - Technical details
- **📌 Blockquotes** - Important notes
- **🎯 Structured formatting** - Clean, professional appearance

## 🔍 Development Features

### **Logging**
- **Colored output** - Easy debugging
- **Request tracking** - Full request/response logging
- **Error details** - Comprehensive error information
- **Tool execution** - GraphQL query and response logging

### **Error Handling**
- **Graceful degradation** - Fallback responses
- **User-friendly messages** - Clear error communication
- **Recursion management** - Prevents infinite loops
- **Network resilience** - Handles API failures

### **Performance**
- **Single tool calls** - Optimized query execution
- **Efficient GraphQL** - Minimal field selection
- **Response caching** - Memory-based conversation state
- **Fast responses** - Optimized processing pipeline

## 🚨 Troubleshooting

### **Common Issues**

**Backend not starting:**
```bash
# Check Python version
python --version

# Verify virtual environment
pip list

# Check environment variables
python -c "from dotenv import load_dotenv; load_dotenv(); import os; print(os.getenv('AZURE_OPENAI_API_KEY'))"
```

**Frontend not loading:**
```bash
# Clear cache
yarn cache clean

# Reinstall dependencies
rm -rf node_modules yarn.lock
yarn install

# Check port conflicts
netstat -ano | findstr :4000
```

**AI agent errors:**
- Verify Azure OpenAI credentials
- Check GraphQL API connectivity
- Review recursion limit settings
- Validate tool schemas