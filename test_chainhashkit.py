# test_chainhashkit.py
"""
Tests for ChainHashKit module.
"""

import unittest
from chainhashkit import ChainHashKit

class TestChainHashKit(unittest.TestCase):
    """Test cases for ChainHashKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainHashKit()
        self.assertIsInstance(instance, ChainHashKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainHashKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
