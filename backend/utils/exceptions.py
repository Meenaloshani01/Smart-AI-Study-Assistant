"""Custom exceptions for the AI Study Assistant"""

class StudyAssistantError(Exception):
    """Base exception for Study Assistant errors"""
    pass

class APIError(StudyAssistantError):
    """Raised when API calls fail"""
    pass

class FileProcessingError(StudyAssistantError):
    """Raised when file processing fails"""
    pass

class VectorStoreError(StudyAssistantError):
    """Raised when vector store operations fail"""
    pass

class ValidationError(StudyAssistantError):
    """Raised when input validation fails"""
    pass