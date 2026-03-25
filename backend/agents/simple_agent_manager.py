"""
Simple Agent Manager for AI Study Assistant
"""

import logging
from typing import Dict, Any

logger = logging.getLogger(__name__)

class SimpleAgentManager:
    """Simple agent manager for basic functionality"""
    
    def __init__(self):
        self.agents = {
            "memory": "Dr. Memory",
            "doubt": "Prof. Solver", 
            "summary": "Ms. Synthesis",
            "quiz": "Mr. Examiner"
        }
    
    def get_system_status(self) -> str:
        """Get system status"""
        return "operational"
    
    def process_request(self, agent_type: str, request: str) -> Dict[str, Any]:
        """Process a request with the specified agent"""
        return {
            "response": f"Response from {self.agents.get(agent_type, 'Unknown Agent')}",
            "success": True
        }

# Global instance
_global_manager = None

def get_global_manager() -> SimpleAgentManager:
    """Get the global agent manager instance"""
    global _global_manager
    if _global_manager is None:
        _global_manager = SimpleAgentManager()
    return _global_manager