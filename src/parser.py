 
"""
Resume Parser Module
Extracts text from PDF and DOCX files
"""

import pdfplumber
from docx import Document
import re
from pathlib import Path


class ResumeParser:
    """Extract text from resume files."""
    
    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.text = ""
        
    def parse(self):
        """Parse resume based on file extension."""
        if self.file_path.suffix.lower() == '.pdf':
            self.text = self._parse_pdf()
        elif self.file_path.suffix.lower() in ['.docx', '.doc']:
            self.text = self._parse_docx()
        else:
            raise ValueError(f"Unsupported format: {self.file_path.suffix}")
        
        self.text = self._clean_text(self.text)
        return self.text
    
    def _parse_pdf(self):
        """Extract text from PDF."""
        text = ""
        try:
            with pdfplumber.open(self.file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            raise Exception(f"Error reading PDF: {str(e)}")
        return text
    
    def _parse_docx(self):
        """Extract text from DOCX."""
        text = ""
        try:
            doc = Document(self.file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            raise Exception(f"Error reading DOCX: {str(e)}")
        return text
    
    def _clean_text(self, text):
        """Clean extracted text."""
        # Remove URLs
        text = re.sub(r'http\S+|www\S+', '', text)
        # Remove emails
        text = re.sub(r'\S+@\S+', '', text)
        # Remove phone numbers
        text = re.sub(r'\+?\d[\d\s\-\(\)]{7,}\d', '', text)
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        return text


if __name__ == "__main__":
    print("Parser module created successfully!")