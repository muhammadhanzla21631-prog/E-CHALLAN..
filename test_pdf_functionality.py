import unittest
import os
import sys
from generate_pdf import PDF
from pypdf import PdfReader

class TestPDFFunctionality(unittest.TestCase):
    def setUp(self):
        self.test_pdf = "test_output.pdf"
        if os.path.exists(self.test_pdf):
            os.remove(self.test_pdf)

    def tearDown(self):
        if os.path.exists(self.test_pdf):
            os.remove(self.test_pdf)

    def test_pdf_generation(self):
        """Test if PDF is generated successfully"""
        pdf = PDF()
        pdf.alias_nb_pages()
        pdf.add_page()
        pdf.chapter_title('1. Test Title', 'Test Subtitle')
        pdf.chapter_body("This is a test body content.")
        pdf.output(self.test_pdf, 'F')
        
        self.assertTrue(os.path.exists(self.test_pdf), "PDF file should be created")
        self.assertGreater(os.path.getsize(self.test_pdf), 0, "PDF file should not be empty")

    def test_pdf_content_reading(self):
        """Test if content can be read from generated PDF"""
        # First generate a PDF with specific content
        pdf = PDF()
        pdf.add_page()
        test_text = "Unique Test Content 12345"
        pdf.set_font('Arial', '', 12)
        pdf.cell(0, 10, test_text, 0, 1)
        pdf.output(self.test_pdf, 'F')

        # Now read it
        reader = PdfReader(self.test_pdf)
        page = reader.pages[0]
        extracted_text = page.extract_text()
        
        self.assertIn(test_text, extracted_text, f"Extracted text should contain '{test_text}'")

    def test_pdf_metadata(self):
        """Test if PDF metadata is correct"""
        pdf = PDF()
        pdf.add_page()
        pdf.output(self.test_pdf, 'F')
        
        reader = PdfReader(self.test_pdf)
        self.assertEqual(len(reader.pages), 1, "PDF should have exactly 1 page")

if __name__ == "__main__":
    unittest.main()
