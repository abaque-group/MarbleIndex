# test_marbleindex.py
"""
Tests for MarbleIndex module.
"""

import unittest
from marbleindex import MarbleIndex

class TestMarbleIndex(unittest.TestCase):
    """Test cases for MarbleIndex class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = MarbleIndex()
        self.assertIsInstance(instance, MarbleIndex)
        
    def test_run_method(self):
        """Test the run method."""
        instance = MarbleIndex()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
