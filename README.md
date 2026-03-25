# 🤖 AI Study Assistant

A professional AI-powered study companion with specialized agents for different learning tasks. Upload your study materials and interact with intelligent agents that can answer questions, create summaries, and generate quizzes.

![AI Study Assistant](https://img.shields.io/badge/AI-Study%20Assistant-blue?style=for-the-badge&logo=react)
![Version](https://img.shields.io/badge/version-3.0.0-green?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-orange?style=for-the-badge)

## ✨ Features

### 🎯 **4 Specialized AI Agents**
- **🧠 Dr. Memory** - Information Retrieval & Context Analysis
- **🎓 Prof. Solver** - Problem Solving & Explanations  
- **📋 Ms. Synthesis** - Content Analysis & Synthesis
- **🎯 Mr. Examiner** - Assessment Design & Evaluation

### 📚 **Smart Document Processing**
- Upload PDF, DOCX, and TXT files
- Automatic text extraction and chunking
- Vector embeddings for semantic search
- Context-aware responses from your materials

### 💬 **Advanced Chat Interface**
- Real-time conversations with AI agents
- Conversation history and context memory
- Professional dark theme UI
- Keyboard shortcuts (Enter to send, Ctrl+K to clear)

### 🎨 **Professional UI/UX**
- Modern dark theme with gradients
- Responsive design for all devices
- Smooth animations and micro-interactions
- Error boundaries and loading states

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+
- Google Gemini API Key

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd ai-study-assistant
```

### 2. Backend Setup
```bash
cd backend
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Add your GOOGLE_API_KEY to .env file
```

### 3. Frontend Setup
```bash
cd frontend
npm install
```

### 4. Start the Application
```bash
# Terminal 1 - Backend
cd backend
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2 - Frontend  
cd frontend
npm start
```

### 5. Access the Application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

## 🏗️ Architecture

### Backend (FastAPI + Python)
```
backend/
├── agents/                 # AI Agent System
│   ├── base_agent.py      # Abstract base class
│   ├── memory_agent.py    # Document retrieval agent
│   ├── doubt_solver_agent.py # Q&A agent
│   ├── summarizer_agent.py   # Summary generation
│   ├── quiz_agent.py      # Quiz creation
│   └── agent_manager.py   # Agent orchestration
├── utils/                 # Utility modules
│   ├── embeddings.py      # Vector embeddings
│   ├── vector_store.py    # Document storage
│   ├── pdf_reader.py      # File processing
│   └── exceptions.py      # Custom exceptions
├── config.py             # Configuration
└── main.py              # FastAPI application
```

### Frontend (React + TypeScript)
```
frontend/src/
├── components/           # React components
│   ├── LandingPage.tsx  # Marketing landing page
│   ├── AgentsPage.tsx   # Main agent interface
│   ├── ChatInterface.tsx # Chat with agents
│   ├── FileUpload.tsx   # Document upload
│   ├── ContentGeneration.tsx # Summary/Quiz generation
│   └── ErrorBoundary.tsx # Error handling
├── services/            # API integration
│   └── apiService.ts    # Backend communication
└── App.tsx             # Main application
```

## 🎯 Usage Guide

### 1. **Upload Documents**
- Drag & drop or click to upload PDF, DOCX, or TXT files
- System automatically processes and indexes content
- Vector embeddings enable semantic search

### 2. **Chat with Agents**
- **Dr. Memory**: Ask questions about uploaded documents
- **Prof. Solver**: Get explanations and solve problems
- Both agents maintain conversation context

### 3. **Generate Content**
- **Ms. Synthesis**: Create comprehensive summaries from documents
- **Mr. Examiner**: Generate quizzes with multiple difficulty levels
- Download generated content as text files

### 4. **Keyboard Shortcuts**
- `Enter`: Send message
- `Ctrl+K`: Clear chat history
- `Shift+Enter`: New line in chat

## 🔧 Configuration

### Environment Variables (.env)
```bash
# Required
GOOGLE_API_KEY=your_gemini_api_key_here

# Optional
GEMINI_MODEL=gemini-1.5-flash
ALLOWED_FILE_TYPES=pdf,docx,txt
MAX_FILE_SIZE_MB=10
CHUNK_SIZE=1000
CHUNK_OVERLAP=200
```

### API Endpoints
- `GET /api/health` - System health check
- `POST /api/upload` - Upload documents
- `POST /api/question` - Ask questions
- `POST /api/summary/documents` - Generate summaries
- `POST /api/quiz/documents` - Generate quizzes
- `GET /api/stats` - System statistics

## 🎨 Customization

### Adding New Agents
1. Create new agent class extending `BaseAgent`
2. Implement `can_handle()` and `process()` methods
3. Register in `AgentManager`
4. Add to frontend agent list

### Styling
- Modify `frontend/src/App.css` for global styles
- Update color scheme in CSS variables
- Customize component-specific styles

### API Integration
- Extend `apiService.ts` for new endpoints
- Add new request/response types
- Update component logic

## 🚀 Deployment

### Docker (Recommended)
```bash
# Build and run with Docker Compose
docker-compose up --build
```

### Manual Deployment
1. Build frontend: `npm run build`
2. Serve static files with backend
3. Configure environment variables
4. Use production WSGI server (gunicorn)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Google Gemini AI** for powerful language models
- **React & FastAPI** for robust frameworks
- **Lucide React** for beautiful icons
- **Modern web technologies** for seamless experience

## 📞 Support

- 📧 Email: support@aistudyassistant.com
- 💬 Discord: [Join our community](https://discord.gg/aistudyassistant)
- 📖 Documentation: [Full docs](https://docs.aistudyassistant.com)
- 🐛 Issues: [GitHub Issues](https://github.com/your-repo/issues)

---

**Built with ❤️ for students worldwide. Transform your learning experience with AI!**