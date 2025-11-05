#!/usr/bin/env python3
import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_text_from_docx(docx_path):
    """Extract text from a .docx file"""
    namespace = {
        'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
    }
    
    text_content = []
    
    try:
        with zipfile.ZipFile(docx_path, 'r') as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.fromstring(xml_content)
            
            # Extract all text elements
            for paragraph in tree.findall('.//w:p', namespace):
                para_text = []
                for text in paragraph.findall('.//w:t', namespace):
                    if text.text:
                        para_text.append(text.text)
                if para_text:
                    text_content.append(''.join(para_text))
                else:
                    text_content.append('')  # Empty paragraph
            
            return '\n'.join(text_content)
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 extract_docx.py <path_to_docx>")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    text = extract_text_from_docx(docx_path)
    print(text)
