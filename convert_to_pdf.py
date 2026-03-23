"""
PDF Converter Script
Convert Markdown files to PDF format
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
import os

def markdown_to_pdf(input_file, output_file):
    """
    Convert markdown file to PDF
    """
    
    # Check if input file exists
    if not os.path.exists(input_file):
        print(f"Error: File '{input_file}' not found!")
        return False
    
    try:
        # Create PDF document
        doc = SimpleDocTemplate(
            output_file,
            pagesize=A4,
            rightMargin=0.5*inch,
            leftMargin=0.5*inch,
            topMargin=0.75*inch,
            bottomMargin=0.75*inch
        )
        
        # Container for PDF elements
        elements = []
        
        # Define styles
        styles = getSampleStyleSheet()
        
        # Custom styles
        title_style = ParagraphStyle(
            'CustomTitle',
            parent=styles['Heading1'],
            fontSize=24,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=30,
            alignment=TA_CENTER,
            fontName='Helvetica-Bold'
        )
        
        heading1_style = ParagraphStyle(
            'CustomHeading1',
            parent=styles['Heading1'],
            fontSize=16,
            textColor=colors.HexColor('#667eea'),
            spaceAfter=12,
            spaceBefore=12,
            fontName='Helvetica-Bold'
        )
        
        heading2_style = ParagraphStyle(
            'CustomHeading2',
            parent=styles['Heading2'],
            fontSize=14,
            textColor=colors.HexColor('#764ba2'),
            spaceAfter=10,
            spaceBefore=10,
            fontName='Helvetica-Bold'
        )
        
        normal_style = ParagraphStyle(
            'CustomNormal',
            parent=styles['Normal'],
            fontSize=11,
            alignment=TA_JUSTIFY,
            spaceAfter=12
        )
        
        # Read markdown file
        with open(input_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Parse markdown content
        lines = content.split('\n')
        
        for line in lines:
            line = line.strip()
            
            if not line:
                elements.append(Spacer(1, 0.1*inch))
            
            elif line.startswith('# '):
                title = line.replace('# ', '')
                elements.append(Paragraph(title, title_style))
            
            elif line.startswith('## '):
                heading = line.replace('## ', '')
                elements.append(Paragraph(heading, heading1_style))
            
            elif line.startswith('### '):
                subheading = line.replace('### ', '')
                elements.append(Paragraph(subheading, heading2_style))
            
            elif line.startswith('- '):
                bullet = line.replace('- ', '• ')
                elements.append(Paragraph(bullet, normal_style))
            
            elif line.startswith('| '):
                # Skip table lines for now (complex parsing)
                elements.append(Paragraph(line, normal_style))
            
            else:
                if line:
                    elements.append(Paragraph(line, normal_style))
        
        # Build PDF
        doc.build(elements)
        print(f"✅ PDF created successfully: {output_file}")
        return True
    
    except ImportError:
        print("❌ Error: reportlab library not installed!")
        print("Install it with: pip install reportlab")
        return False
    except Exception as e:
        print(f"❌ Error creating PDF: {str(e)}")
        return False

if __name__ == '__main__':
    # Input and output files
    input_markdown = 'DESIGN_DOCUMENT.md'
    output_pdf = 'DESIGN_DOCUMENT.pdf'
    
    print(f"Converting {input_markdown} to PDF...")
    
    if markdown_to_pdf(input_markdown, output_pdf):
        print(f"📄 File saved as: {output_pdf}")
    else:
        print("Failed to create PDF")
