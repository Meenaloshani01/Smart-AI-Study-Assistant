#!/usr/bin/env python3

# Test script to check imports
try:
    from config import Config
    print("✓ Config imported successfully")
    
    from utils.exceptions import StudyAssistantError
    print("✓ Exceptions imported successfully")
    
    from utils.vector_store import VectorStore
    print("✓ VectorStore imported successfully")
    
    from utils.pdf_reader import read_file, split_text
    print("✓ PDF reader imported successfully")
    
    from agents.base_agent import BaseAgent
    print("✓ BaseAgent imported successfully")
    
    from agents.agent_manager import EnhancedAgentManager, get_global_manager
    print("✓ AgentManager imported successfully")
    
    print("\n🎉 All imports successful!")
    
except Exception as e:
    print(f"❌ Import error: {e}")
    import traceback
    traceback.print_exc()