import unittest
import io
import os
from fpdf import FPDF
from datetime import datetime

# Import the tests
from test_pdf_functionality import TestPDFFunctionality

class PDFReport(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 16)
        self.cell(0, 10, 'E-Challan System - Unit Test Report', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

def run_tests_and_generate_report():
    # Run tests and capture output
    suite = unittest.TestLoader().loadTestsFromTestCase(TestPDFFunctionality)
    stream = io.StringIO()
    runner = unittest.TextTestRunner(stream=stream, verbosity=2)
    result = runner.run(suite)
    
    test_output = stream.getvalue()
    
    # Generate PDF
    pdf = PDFReport()
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Summary Info
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Test Summary', 0, 1)
    pdf.set_font('Arial', '', 10)
    pdf.cell(0, 7, f"Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}", 0, 1)
    pdf.cell(0, 7, f"Total Tests Run: {result.testsRun}", 0, 1)
    
    status = "PASSED" if result.wasSuccessful() else "FAILED"
    color = (0, 128, 0) if result.wasSuccessful() else (255, 0, 0)
    
    pdf.set_text_color(*color)
    pdf.set_font('Arial', 'B', 10)
    pdf.cell(0, 7, f"Overall Status: {status}", 0, 1)
    pdf.set_text_color(0, 0, 0)
    pdf.ln(5)
    
    # Detailed Results
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, 'Detailed Test Output', 0, 1)
    pdf.set_font('Courier', '', 9)
    
    # Multi-cell for the long output
    pdf.multi_cell(0, 5, test_output)
    
    output_file = "Unit_Test_Report.pdf"
    pdf.output(output_file, 'F')
    print(f"Unit Test Report generated: {output_file}")

if __name__ == "__main__":
    run_tests_and_generate_report()
