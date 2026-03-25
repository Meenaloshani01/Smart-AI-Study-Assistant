from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import logging
import os
from io import BytesIO

# Import your existing modules
from agents.simple_agent_manager import get_global_manager
from utils.simple_vector_store import get_vector_store
from utils.pdf_reader import read_file, split_text
from config import Config
from utils.exceptions import StudyAssistantError

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global instances
vector_db = get_vector_store()
agent_manager = get_global_manager()

# FastAPI app
app = FastAPI(
    title="StudyMind AI API",
    description="AI-powered study assistant with multiple specialized agents",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models
class QuestionRequest(BaseModel):
    question: str
    agent_type: str = "memory"

class QuestionResponse(BaseModel):
    answer: str
    success: bool
    error: Optional[str] = None
    agent_used: str
    response_time: float

class SummaryRequest(BaseModel):
    text: str
    max_length: Optional[int] = 500

class QuizRequest(BaseModel):
    text: str
    num_questions: Optional[int] = 5

class FileUploadResponse(BaseModel):
    success: bool
    message: str
    filename: str
    chunks_created: int

class StatsResponse(BaseModel):
    total_documents: int
    total_chunks: int
    index_initialized: bool
    system_status: str

class AgentInfo(BaseModel):
    id: str
    name: str
    description: str
    status: str
    capabilities: List[str]

# Routes
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "StudyMind AI API",
        "version": "1.0.0",
        "status": "operational",
        "endpoints": ["/docs", "/health", "/api/agents", "/api/ask", "/api/upload"]
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    try:
        stats = vector_db.get_stats()
        return {
            "status": "healthy",
            "timestamp": "2024-01-01T00:00:00Z",
            "database": {
                "connected": True,
                "documents": stats["total_documents"]
            },
            "agents": {
                "available": 4,
                "status": "operational"
            }
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {"status": "unhealthy", "error": str(e)}

@app.get("/api/agents", response_model=List[AgentInfo])
async def get_agents():
    """Get list of available agents"""
    return [
        AgentInfo(id="memory", name="Dr. Memory", description="Retrieves information from uploaded documents", status="active", capabilities=["document_search", "context_retrieval"]),
        AgentInfo(id="doubt", name="Prof. Solver", description="Answers questions and explains concepts", status="active", capabilities=["question_answering", "explanation"]),
        AgentInfo(id="summary", name="Ms. Synthesis", description="Creates summaries from documents", status="active", capabilities=["summarization", "content_analysis"]),
        AgentInfo(id="quiz", name="Mr. Examiner", description="Generates quizzes and assessments", status="active", capabilities=["quiz_generation", "assessment"])
    ]

@app.get("/api/system/status")
async def get_system_status():
    """Get comprehensive system status"""
    return {"status": "operational", "agents_ready": 4}

@app.get("/api/stats", response_model=StatsResponse)
async def get_stats():
    """Get vector database and system statistics"""
    db_stats = vector_db.get_stats()
    
    return StatsResponse(
        total_documents=db_stats["total_documents"],
        total_chunks=db_stats["total_chunks"],
        index_initialized=True,
        system_status="operational"
    )

@app.post("/api/ask", response_model=QuestionResponse)
async def ask_question(request: QuestionRequest):
    """Ask a question to the AI agents"""
    try:
        logger.info(f"Received question: {request.question[:100]}...")
        
        # Simple response for now
        if len(vector_db.documents) == 0:
            answer = "I don't have any documents to reference yet. Please upload some study materials first, or ask me a general question and I'll do my best to help!"
        else:
            # Search for relevant documents
            results = vector_db.similarity_search(request.question, k=3)
            if results:
                context = "\n".join([doc["text"][:500] for doc in results])
                answer = f"Based on your uploaded documents: {context[:1000]}..."
            else:
                answer = "I couldn't find specific information about that in your documents, but I'm here to help with any questions you have!"
        
        return QuestionResponse(
            answer=answer,
            success=True,
            agent_used=request.agent_type,
            response_time=0.5
        )
        
    except Exception as e:
        logger.error(f"Error processing question: {e}")
        return QuestionResponse(
            answer="I encountered an error processing your question. Please try again.",
            success=False,
            error=str(e),
            agent_used=request.agent_type,
            response_time=0.0
        )

@app.post("/api/upload", response_model=FileUploadResponse)
async def upload_file(file: UploadFile = File(...)):
    """Upload and process a document"""
    try:
        logger.info(f"Uploading file: {file.filename}")
        
        # Read file content
        content = await file.read()
        
        # Process the file - extract file extension
        file_extension = file.filename.split('.')[-1].lower() if '.' in file.filename else ''
        text_content = read_file(BytesIO(content), file_extension)
        
        if not text_content or not text_content.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from file")
        
        # Split into chunks
        chunks = split_text(text_content)
        
        if not chunks:
            raise HTTPException(status_code=400, detail="No content chunks created from file")
        
        # Add to vector store
        metadata = [{"filename": file.filename, "chunk_id": i} for i in range(len(chunks))]
        success = vector_db.add_documents(chunks, metadata)
        
        if not success:
            raise HTTPException(status_code=500, detail="Failed to add documents to vector store")
        
        logger.info(f"Successfully processed {file.filename}: {len(chunks)} chunks created")
        
        return FileUploadResponse(
            success=True,
            message=f"Successfully uploaded and processed {file.filename}",
            filename=file.filename,
            chunks_created=len(chunks)
        )
        
    except Exception as e:
        logger.error(f"Error uploading file {file.filename}: {e}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.post("/api/summary")
async def generate_summary(request: SummaryRequest):
    """Generate summary from text"""
    try:
        # Simple summary for now
        text = request.text[:1000]  # Limit text length
        summary = f"Summary: {text[:200]}..." if len(text) > 200 else f"Summary: {text}"
        
        return {"summary": summary, "success": True}
        
    except Exception as e:
        logger.error(f"Error generating summary: {e}")
        return {"summary": "Error generating summary", "success": False, "error": str(e)}

@app.post("/api/summary/documents")
async def generate_summary_from_documents():
    """Generate summary from uploaded documents"""
    try:
        if len(vector_db.documents) == 0:
            return {"summary": "No documents uploaded yet. Please upload some study materials first.", "success": False}
        
        # Get all document text
        all_text = " ".join([doc["text"] for doc in vector_db.documents[:5]])  # Limit to first 5 docs
        summary = f"Summary of uploaded documents: {all_text[:500]}..."
        
        return {"summary": summary, "success": True}
        
    except Exception as e:
        logger.error(f"Error generating summary from documents: {e}")
        return {"summary": "Error generating summary", "success": False, "error": str(e)}

@app.post("/api/quiz")
async def generate_quiz(request: QuizRequest):
    """Generate quiz from text"""
    try:
        # Simple quiz generation
        quiz = f"Quiz based on: {request.text[:100]}...\n\n1. What is the main topic?\n2. Explain the key concepts.\n3. What are the important points?"
        
        return {"quiz": quiz, "success": True}
        
    except Exception as e:
        logger.error(f"Error generating quiz: {e}")
        return {"quiz": "Error generating quiz", "success": False, "error": str(e)}

@app.post("/api/quiz/documents")
async def generate_quiz_from_documents(num_questions: int = 5):
    """Generate quiz from uploaded documents"""
    try:
        if len(vector_db.documents) == 0:
            return {"quiz": "No documents uploaded yet. Please upload some study materials first.", "success": False}
        
        # Simple quiz from documents
        quiz = f"Quiz from your uploaded documents:\n\n"
        for i in range(min(num_questions, 3)):
            quiz += f"{i+1}. What are the key points from the uploaded materials?\n"
        
        return {"quiz": quiz, "success": True}
        
    except Exception as e:
        logger.error(f"Error generating quiz from documents: {e}")
        return {"quiz": "Error generating quiz", "success": False, "error": str(e)}

@app.delete("/api/clear")
async def clear_data():
    """Clear all uploaded documents and data"""
    try:
        success = vector_db.clear()
        if success:
            return {"message": "All data cleared successfully", "success": True}
        else:
            return {"message": "Failed to clear data", "success": False}
    except Exception as e:
        logger.error(f"Error clearing data: {e}")
        return {"message": f"Error clearing data: {str(e)}", "success": False}

@app.get("/api/files")
async def list_files():
    """List all uploaded files"""
    try:
        files = list(set([doc["metadata"].get("filename", "unknown") for doc in vector_db.documents]))
        return {"files": files, "count": len(files)}
    except Exception as e:
        logger.error(f"Error listing files: {e}")
        return {"files": [], "count": 0}

@app.get("/api/conversation/{session_id}")
async def get_conversation_history(session_id: str):
    """Get conversation history for a session"""
    return {"messages": [], "session_id": session_id}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)