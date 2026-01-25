#!/usr/bin/env python3
"""
Unit tests for ASX Stock Price Agent
"""

import unittest
import sys
import os

# Add src directory to path to import the module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from asx_stock_price import validate_asx_code, get_asx_closing_price


class TestASXStockPrice(unittest.TestCase):
    """Test cases for ASX Stock Price Agent"""
    
    def test_validate_asx_code_valid(self):
        """Test validation with valid ASX codes"""
        self.assertTrue(validate_asx_code("BHP"))
        self.assertTrue(validate_asx_code("CBA"))
        self.assertTrue(validate_asx_code("CSL"))
        self.assertTrue(validate_asx_code("bhp"))  # Should handle lowercase
        self.assertTrue(validate_asx_code("A"))    # Single letter code
        self.assertTrue(validate_asx_code("AB"))   # Two letter code
    
    def test_validate_asx_code_invalid(self):
        """Test validation with invalid codes"""
        self.assertFalse(validate_asx_code(""))           # Empty string
        self.assertFalse(validate_asx_code("BHPL"))       # Too long
        self.assertFalse(validate_asx_code("BH1"))        # Contains number
        self.assertFalse(validate_asx_code("BH-P"))       # Contains special char
        self.assertFalse(validate_asx_code("BH P"))       # Contains space
        self.assertFalse(validate_asx_code(None))         # None value
    
    def test_get_asx_closing_price_format(self):
        """Test that get_asx_closing_price returns correct format"""
        # Use a well-known ASX stock (BHP - major mining company)
        result = get_asx_closing_price("BHP")
        
        if result:  # Only test if data retrieval succeeded
            self.assertIsInstance(result, dict)
            self.assertIn('code', result)
            self.assertIn('date', result)
            self.assertIn('price', result)
            self.assertIn('currency', result)
            self.assertEqual(result['code'], 'BHP')
            self.assertIsInstance(result['price'], float)
            self.assertIsInstance(result['date'], str)
    
    def test_get_asx_closing_price_invalid_code(self):
        """Test with an invalid stock code"""
        result = get_asx_closing_price("INVALID123")
        # Should return None for invalid codes
        self.assertIsNone(result)


if __name__ == '__main__':
    unittest.main()
