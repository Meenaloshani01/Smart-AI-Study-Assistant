from pypdf import PdfReader
import docx
import logging
from typing import List, Union, BinaryIO
from config import Config
from utils.exceptions import FileProcessingError, ValidationError

logger = logging.getLogger(__name__)

def validate_file(file, max_size_mb: int = Config.MAX_FILE_SIZE_MB) -> None:
    """Validate uploaded file"""
    if not file:
        raise ValidationError("No file provided")
    
    # Check file size
    file.seek(0, 2)  # Seek to end
    size_mb = file.tell() / (1024 * 1024)
    file.seek(0)  # Reset to beginning
    
    if size_mb > max_size_mb:
        raise ValidationError(f"File size ({size_mb:.1f}MB) exceeds maximum allowed size ({max_size_mb}MB)")

def split_text(text: str, chunk_size: int = Config.CHUNK_SIZE, overlap: int = Config.CHUNK_OVERLAP) -> List[str]:
    """Split text into overlapping chunks for better context preservation"""
    if not text or not text.strip():
        return []
    
    chunks = []
    start = 0
    
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        
        # Try to break at sentence boundaries
        if end < len(text) and '.' in chunk:
            last_period = chunk.rfind('.')
            if last_period > chunk_size * 0.7:  # Only if we don't lose too much text
                chunk = chunk[:last_period + 1]
                end = start + len(chunk)
        
        chunks.append(chunk.strip())
        start = end - overlap
        
        if start >= len(text):
            break
    
    return [chunk for chunk in chunks if chunk]  # Remove empty chunks

def read_pdf(file: BinaryIO) -> str:
    """Extract text from PDF file with error handling"""
    try:
        validate_file(file)
        reader = PdfReader(file)
        text = ""
        
        for page_num, page in enumerate(reader.pages):
            try:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
            except Exception as e:
                logger.warning(f"Failed to extract text from page {page_num + 1}: {e}")
                continue
        
        if not text.strip():
            raise FileProcessingError("No text could be extracted from the PDF")
        
        logger.info(f"Successfully extracted {len(text)} characters from PDF")
        return text
        
    except Exception as e:
        if isinstance(e, (FileProcessingError, ValidationError)):
            raise
        raise FileProcessingError(f"Failed to read PDF: {str(e)}")

def read_docx(file: BinaryIO) -> str:
    """Extract text from DOCX file"""
    try:
        validate_file(file)
        doc = docx.Document(file)
        text = ""
        
        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text += paragraph.text + "\n"
        
        if not text.strip():
            raise FileProcessingError("No text could be extracted from the DOCX file")
        
        logger.info(f"Successfully extracted {len(text)} characters from DOCX")
        return text
        
    except Exception as e:
        if isinstance(e, (FileProcessingError, ValidationError)):
            raise
        raise FileProcessingError(f"Failed to read DOCX: {str(e)}")

def read_txt(file: BinaryIO) -> str:
    """Extract text from TXT file"""
    try:
        validate_file(file)
        text = file.read().decode('utf-8')
        
        if not text.strip():
            raise FileProcessingError("The text file is empty")
        
        logger.info(f"Successfully read {len(text)} characters from TXT file")
        return text
        
    except UnicodeDecodeError:
        raise FileProcessingError("Unable to decode text file. Please ensure it's in UTF-8 format")
    except Exception as e:
        if isinstance(e, (FileProcessingError, ValidationError)):
            raise
        raise FileProcessingError(f"Failed to read text file: {str(e)}")

def read_file(file: BinaryIO, file_type: str) -> str:
    """Read file based on its type"""
    file_type = file_type.lower()
    
    if file_type == "pdf":
        return read_pdf(file)
    elif file_type == "docx":
        return read_docx(file)
    elif file_type == "txt":
        return read_txt(file)
    else:
        raise ValidationError(f"Unsupported file type: {file_type}")