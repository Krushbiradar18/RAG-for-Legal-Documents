#!/usr/bin/env python3
"""
Sample Legal Document Generator

This script creates a sample legal document PDF for testing the RAG system.
"""

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_JUSTIFY, TA_CENTER
from reportlab.lib import colors

def create_sample_legal_document(output_path="sample_legal_document.pdf"):
    """
    Create a sample legal document PDF with some basic legal text.
    
    Args:
        output_path: Path where the PDF will be saved
    """
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Create custom styles
    styles.add(ParagraphStyle(name='Justify', alignment=TA_JUSTIFY))
    styles.add(ParagraphStyle(
        name='CustomHeading1',
        parent=styles['Heading1'],
        alignment=TA_CENTER,
        spaceAfter=12
    ))
    
    # Content for the document
    content = []
    
    # Title
    content.append(Paragraph("AGREEMENT FOR CONSULTING SERVICES", styles['CustomHeading1']))
    content.append(Spacer(1, 12))
    
    # Date
    content.append(Paragraph("Effective Date: September 8, 2025", styles['Justify']))
    content.append(Spacer(1, 12))
    
    # Parties
    content.append(Paragraph(
        "This Consulting Agreement (the \"Agreement\") is entered into by and between:", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "ACME Corporation, a company organized under the laws of Delaware, with its principal place of business at 123 Main Street, Anytown, USA (\"Client\").", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "AND", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "John Doe Consulting LLC, a limited liability company organized under the laws of California, with its principal place of business at 456 Oak Avenue, Othertown, USA (\"Consultant\").", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 1
    content.append(Paragraph("1. SERVICES", styles['Heading2']))
    content.append(Paragraph(
        "1.1 Scope of Services. Consultant shall provide consulting services (the \"Services\") as described in Exhibit A attached hereto and incorporated herein by reference. Consultant shall perform the Services in a professional and workmanlike manner, consistent with industry standards.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "1.2 Additional Services. Any services outside the scope specified in Exhibit A shall be considered additional services (\"Additional Services\"). Consultant shall not perform any Additional Services without prior written approval from Client.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 2
    content.append(Paragraph("2. COMPENSATION", styles['Heading2']))
    content.append(Paragraph(
        "2.1 Service Fees. Client shall pay Consultant for the Services at the rate of $150.00 per hour, with a maximum of 40 hours per week unless otherwise agreed in writing.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "2.2 Expenses. Client shall reimburse Consultant for reasonable expenses incurred in connection with the Services, provided that such expenses are approved in advance in writing by Client and Consultant provides appropriate documentation of such expenses.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "2.3 Payment Terms. Consultant shall invoice Client bi-weekly for Services performed and expenses incurred. Client shall pay each invoice within thirty (30) days of receipt.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 3
    content.append(Paragraph("3. TERM AND TERMINATION", styles['Heading2']))
    content.append(Paragraph(
        "3.1 Term. This Agreement shall commence on the Effective Date and shall continue for a period of one (1) year, unless earlier terminated as provided herein (the \"Term\").", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "3.2 Termination for Convenience. Either party may terminate this Agreement for any reason upon thirty (30) days' prior written notice to the other party.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "3.3 Termination for Cause. Either party may terminate this Agreement immediately upon written notice if the other party materially breaches this Agreement and fails to cure such breach within fifteen (15) days after receiving written notice thereof.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 4
    content.append(Paragraph("4. CONFIDENTIALITY", styles['Heading2']))
    content.append(Paragraph(
        "4.1 Definition. \"Confidential Information\" means any and all information disclosed by one party (the \"Disclosing Party\") to the other party (the \"Receiving Party\") that is marked as confidential or would reasonably be understood to be confidential given the nature of the information and the circumstances of disclosure, including, but not limited to, business plans, financial information, customer information, and technical specifications.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "4.2 Obligations. The Receiving Party shall: (a) protect the Confidential Information with the same degree of care that it uses to protect its own confidential information, but in no event less than reasonable care; (b) not use the Confidential Information for any purpose outside the scope of this Agreement; and (c) not disclose the Confidential Information to any third party without the prior written consent of the Disclosing Party.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 5
    content.append(Paragraph("5. INTELLECTUAL PROPERTY", styles['Heading2']))
    content.append(Paragraph(
        "5.1 Client Materials. Client shall retain all right, title, and interest in and to any materials provided by Client to Consultant for use in connection with the Services (\"Client Materials\").", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "5.2 Work Product. Consultant hereby assigns to Client all right, title, and interest in and to any work product created by Consultant in the performance of the Services (\"Work Product\"). Consultant shall execute any documents reasonably requested by Client to evidence such assignment.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 6
    content.append(Paragraph("6. LIMITATION OF LIABILITY", styles['Heading2']))
    content.append(Paragraph(
        "6.1 Exclusion of Damages. IN NO EVENT SHALL EITHER PARTY BE LIABLE TO THE OTHER PARTY FOR ANY INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, CONSEQUENTIAL, OR PUNITIVE DAMAGES, INCLUDING LOST PROFITS, REGARDLESS OF THE THEORY OF LIABILITY, EVEN IF SUCH PARTY HAS BEEN ADVISED OF THE POSSIBILITY OF SUCH DAMAGES.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "6.2 Limitation of Liability. EACH PARTY'S TOTAL CUMULATIVE LIABILITY TO THE OTHER PARTY FOR ANY AND ALL CLAIMS ARISING OUT OF OR RELATING TO THIS AGREEMENT SHALL NOT EXCEED THE TOTAL AMOUNT PAID BY CLIENT TO CONSULTANT UNDER THIS AGREEMENT DURING THE TWELVE (12) MONTHS PRECEDING THE EVENT GIVING RISE TO THE CLAIM.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Section 7
    content.append(Paragraph("7. GENERAL PROVISIONS", styles['Heading2']))
    content.append(Paragraph(
        "7.1 Independent Contractor. Consultant is an independent contractor. Nothing in this Agreement shall be construed as creating an employer-employee relationship, partnership, or joint venture between the parties.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "7.2 Assignment. Neither party may assign this Agreement without the prior written consent of the other party, except that either party may assign this Agreement to a successor in connection with a merger, acquisition, or sale of all or substantially all of its assets.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "7.3 Governing Law. This Agreement shall be governed by and construed in accordance with the laws of the State of Delaware, without regard to its conflict of laws principles.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 6))
    content.append(Paragraph(
        "7.4 Entire Agreement. This Agreement constitutes the entire agreement between the parties with respect to the subject matter hereof and supersedes all prior and contemporaneous agreements, proposals, or representations, whether written or oral, relating to such subject matter.", 
        styles['Justify']
    ))
    content.append(Spacer(1, 12))
    
    # Signatures
    content.append(Paragraph("IN WITNESS WHEREOF, the parties have executed this Agreement as of the Effective Date.", styles['Justify']))
    content.append(Spacer(1, 36))
    content.append(Paragraph("ACME CORPORATION:", styles['Justify']))
    content.append(Spacer(1, 24))
    content.append(Paragraph("______________________________", styles['Justify']))
    content.append(Paragraph("By: Jane Smith", styles['Justify']))
    content.append(Paragraph("Title: Chief Executive Officer", styles['Justify']))
    content.append(Spacer(1, 24))
    content.append(Paragraph("JOHN DOE CONSULTING LLC:", styles['Justify']))
    content.append(Spacer(1, 24))
    content.append(Paragraph("______________________________", styles['Justify']))
    content.append(Paragraph("By: John Doe", styles['Justify']))
    content.append(Paragraph("Title: Principal Consultant", styles['Justify']))
    
    # Build the document
    doc.build(content)
    print(f"Sample legal document created at: {output_path}")

if __name__ == "__main__":
    create_sample_legal_document()
