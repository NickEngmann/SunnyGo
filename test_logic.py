#!/usr/bin/env python3
"""
Standalone test for SunnyGo hex color conversion logic.
This tests the hexStringToUIColor function logic without requiring iOS frameworks.
"""

import unittest
import re


def hex_string_to_uicolor(hex_string):
    """
    Python implementation of the Swift hexStringToUIColor function logic.
    
    Args:
        hex_string: A hex color string like "#7EC0EE" or "FF5733"
    
    Returns:
        A tuple (r, g, b) with values 0-255, or (128, 128, 128) for invalid input (gray)
    """
    if not hex_string:
        return (128, 128, 128)  # gray
    
    # Trim whitespace and convert to uppercase
    c_string = hex_string.strip().upper()
    
    # Remove # prefix if present
    if c_string.startswith('#'):
        c_string = c_string[1:]
    
    # Check if length is exactly 6
    if len(c_string) != 6:
        return (128, 128, 128)  # gray
    
    # Validate that all characters are valid hex digits
    if not re.match(r'^[0-9A-F]+$', c_string):
        return (128, 128, 128)  # gray
    
    # Convert hex to RGB values
    try:
        rgb_value = int(c_string, 16)
        r = (rgb_value & 0xFF0000) >> 16
        g = (rgb_value & 0x00FF00) >> 8
        b = rgb_value & 0x0000FF
        return (r, g, b)
    except (ValueError, TypeError):
        return (128, 128, 128)  # gray


class TestHexStringToUIColor(unittest.TestCase):
    
    def test_valid_hex_with_hash(self):
        """Test valid hex colors with # prefix"""
        # Light blue #7EC0EE
        result = hex_string_to_uicolor("#7EC0EE")
        self.assertEqual(result, (126, 192, 238))
        
        # Red #FF0000
        result = hex_string_to_uicolor("#FF0000")
        self.assertEqual(result, (255, 0, 0))
        
        # Green #00FF00
        result = hex_string_to_uicolor("#00FF00")
        self.assertEqual(result, (0, 255, 0))
        
        # Blue #0000FF
        result = hex_string_to_uicolor("#0000FF")
        self.assertEqual(result, (0, 0, 255))
        
        # White #FFFFFF
        result = hex_string_to_uicolor("#FFFFFF")
        self.assertEqual(result, (255, 255, 255))
        
        # Black #000000
        result = hex_string_to_uicolor("#000000")
        self.assertEqual(result, (0, 0, 0))
    
    def test_valid_hex_without_hash(self):
        """Test valid hex colors without # prefix"""
        result = hex_string_to_uicolor("7EC0EE")
        self.assertEqual(result, (126, 192, 238))
        
        result = hex_string_to_uicolor("FF5733")
        self.assertEqual(result, (255, 87, 51))
    
    def test_lowercase_hex(self):
        """Test lowercase hex colors"""
        result = hex_string_to_uicolor("#ff5733")
        self.assertEqual(result, (255, 87, 51))
        
        result = hex_string_to_uicolor("#abcdef")
        self.assertEqual(result, (171, 205, 239))
    
    def test_invalid_hex_wrong_length(self):
        """Test invalid hex colors with wrong length"""
        # Too short (3 chars)
        result = hex_string_to_uicolor("#ABC")
        self.assertEqual(result, (128, 128, 128))  # gray
        
        # Too long (7 chars)
        result = hex_string_to_uicolor("#ABCDEFG")
        self.assertEqual(result, (128, 128, 128))  # gray
        
        # Empty string
        result = hex_string_to_uicolor("")
        self.assertEqual(result, (128, 128, 128))  # gray
        
        # Just hash
        result = hex_string_to_uicolor("#")
        self.assertEqual(result, (128, 128, 128))  # gray
    
    def test_invalid_hex_non_hex_characters(self):
        """Test hex strings with invalid characters"""
        result = hex_string_to_uicolor("#GGGGGG")
        self.assertEqual(result, (128, 128, 128))  # gray
        
        result = hex_string_to_uicolor("#ZZZZZZ")
        self.assertEqual(result, (128, 128, 128))  # gray
        
        result = hex_string_to_uicolor("#12345G")
        self.assertEqual(result, (128, 128, 128))  # gray
    
    def test_whitespace_handling(self):
        """Test that whitespace is properly handled"""
        result = hex_string_to_uicolor("  #7EC0EE  ")
        self.assertEqual(result, (126, 192, 238))
        
        result = hex_string_to_uicolor("\n#FF0000\t")
        self.assertEqual(result, (255, 0, 0))
    
    def test_edge_cases(self):
        """Test edge cases"""
        # None input (should be handled gracefully)
        result = hex_string_to_uicolor(None)
        self.assertEqual(result, (128, 128, 128))  # gray
        
        # Very long string
        result = hex_string_to_uicolor("#" + "A" * 100)
        self.assertEqual(result, (128, 128, 128))  # gray


class TestColorConversionLogic(unittest.TestCase):
    """Additional tests for color conversion logic"""
    
    def test_color_value_ranges(self):
        """Test that RGB values are in valid range 0-255"""
        test_colors = [
            "#000000", "#FFFFFF", "#7EC0EE", "#FF5733",
            "#00FF00", "#FF0000", "#0000FF"
        ]
        
        for color in test_colors:
            r, g, b = hex_string_to_uicolor(color)
            self.assertIn(r, range(256), f"Red value out of range for {color}")
            self.assertIn(g, range(256), f"Green value out of range for {color}")
            self.assertIn(b, range(256), f"Blue value out of range for {color}")
    
    def test_specific_sunnygo_colors(self):
        """Test colors that might be used in the SunnyGo app"""
        # Sky blue
        result = hex_string_to_uicolor("#7EC0EE")
        self.assertEqual(result, (126, 192, 238))
        
        # Orange
        result = hex_string_to_uicolor("#FF5733")
        self.assertEqual(result, (255, 87, 51))
        
        # Green
        result = hex_string_to_uicolor("#4CAF50")
        self.assertEqual(result, (76, 175, 80))


if __name__ == '__main__':
    unittest.main(verbosity=2)
