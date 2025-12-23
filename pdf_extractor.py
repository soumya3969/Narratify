"""
PDF Text Extraction Module
Handles loading PDF files and extracting text content from all pages.
"""

import fitz  # PyMuPDF


def extract_text_from_pdf(filepath: str) -> str:
    """
    Load a PDF file and extract text from all pages.
    
    Args:
        filepath: Path to the PDF file
        
    Returns:
        Combined text from all pages
    """
    try:
        doc = fitz.open(filepath)
        full_text = []
        
        for page_num in range(len(doc)):
            page_text = get_page_text(doc, page_num)
            if page_text.strip():  # Only add non-empty pages
                full_text.append(page_text)
        
        doc.close()
        return "\n\n".join(full_text)
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")


def get_page_text(doc, page_num: int) -> str:
    """
    Extract text from a specific page.
    
    Args:
        doc: PyMuPDF document object
        page_num: Page number (0-indexed)
        
    Returns:
        Text content of the page
    """
    try:
        page = doc[page_num]
        return page.get_text()
    except Exception as e:
        print(f"Warning: Could not extract text from page {page_num + 1}: {str(e)}")
        return ""


def get_pdf_info(filepath: str) -> dict:
    """
    Get information about a PDF file.
    
    Args:
        filepath: Path to the PDF file
        
    Returns:
        Dictionary with PDF metadata (page_count, title, etc.)
    """
    try:
        doc = fitz.open(filepath)
        info = {
            "page_count": len(doc),
            "title": doc.metadata.get("title", ""),
            "author": doc.metadata.get("author", ""),
            "filename": filepath.split("\\")[-1].split("/")[-1]
        }
        doc.close()
        return info
    except Exception as e:
        raise Exception(f"Error reading PDF info: {str(e)}")
