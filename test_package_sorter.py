import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Comprehensive test suite for the package sorting function."""
    
    def test_standard_packages(self):
        """Test packages that should be classified as STANDARD."""
        # Small package, light weight
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Medium package, still within limits
        self.assertEqual(sort(50, 50, 20, 10), "STANDARD")
        
        # Just below bulky volume threshold
        self.assertEqual(sort(99, 99, 101, 19), "STANDARD")
        
        # Just below heavy threshold
        self.assertEqual(sort(100, 100, 50, 19.9), "STANDARD")
        
        # All dimensions below 150cm, volume below 1M, mass below 20kg
        self.assertEqual(sort(149, 149, 45, 19.99), "STANDARD")
    
    def test_special_bulky_packages(self):
        """Test packages that are bulky but not heavy (SPECIAL)."""
        # Large volume, light weight
        self.assertEqual(sort(100, 100, 100, 5), "SPECIAL")
        
        # One dimension >= 150cm
        self.assertEqual(sort(150, 10, 10, 5), "SPECIAL")
        self.assertEqual(sort(10, 150, 10, 5), "SPECIAL")
        self.assertEqual(sort(10, 10, 150, 5), "SPECIAL")
        
        # Volume exactly at threshold
        self.assertEqual(sort(100, 100, 100, 19.9), "SPECIAL")
        
        # Multiple dimensions >= 150cm but not heavy
        self.assertEqual(sort(150, 150, 10, 15), "SPECIAL")
        
        # Very large volume but light
        self.assertEqual(sort(200, 200, 200, 10), "SPECIAL")
    
    def test_special_heavy_packages(self):
        """Test packages that are heavy but not bulky (SPECIAL)."""
        # Heavy but small
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Heavy, exactly at mass threshold
        self.assertEqual(sort(50, 50, 50, 20), "SPECIAL")
        
        # Very heavy but small volume and dimensions
        self.assertEqual(sort(30, 30, 30, 50), "SPECIAL")
        
        # Heavy but volume and dimensions just below bulky thresholds
        self.assertEqual(sort(149, 149, 45, 25), "SPECIAL")
    
    def test_rejected_packages(self):
        """Test packages that are both bulky and heavy (REJECTED)."""
        # Large volume and heavy
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # One dimension >= 150cm and heavy
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")
        self.assertEqual(sort(10, 150, 10, 25), "REJECTED")
        self.assertEqual(sort(10, 10, 150, 30), "REJECTED")
        
        # Multiple large dimensions and very heavy
        self.assertEqual(sort(150, 150, 150, 50), "REJECTED")
        
        # Exactly at both thresholds
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Well above both thresholds
        self.assertEqual(sort(200, 200, 200, 100), "REJECTED")
    
    def test_boundary_conditions(self):
        """Test exact boundary conditions."""
        # Volume exactly 1,000,000 cm³
        self.assertEqual(sort(100, 100, 100, 19.9), "SPECIAL")  # Bulky only
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")   # Bulky and heavy
        
        # Dimension exactly 150cm
        self.assertEqual(sort(150, 10, 10, 19.9), "SPECIAL")   # Bulky only
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")    # Bulky and heavy
        
        # Mass exactly 20kg
        self.assertEqual(sort(149, 10, 10, 20), "SPECIAL")     # Heavy only
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")    # Bulky and heavy
        
        # Just below thresholds
        volume_root = 99.9999  # Results in volume just under 1M
        self.assertEqual(sort(volume_root, volume_root, volume_root, 19.99), "STANDARD")
    
    def test_edge_cases(self):
        """Test various edge cases."""
        # Very small dimensions but heavy
        self.assertEqual(sort(1, 1, 1, 20), "SPECIAL")
        
        # Very large but extremely light
        self.assertEqual(sort(1000, 1000, 1, 0.1), "SPECIAL")
        
        # One dimension very large, others very small
        self.assertEqual(sort(1000, 1, 1, 1), "SPECIAL")
        
        # Minimum valid inputs
        self.assertEqual(sort(0.1, 0.1, 0.1, 0.1), "STANDARD")
    
    def test_input_validation(self):
        """Test input validation for invalid values."""
        # Zero values should raise ValueError
        with self.assertRaises(ValueError):
            sort(0, 10, 10, 10)
        
        with self.assertRaises(ValueError):
            sort(10, 0, 10, 10)
            
        with self.assertRaises(ValueError):
            sort(10, 10, 0, 10)
            
        with self.assertRaises(ValueError):
            sort(10, 10, 10, 0)
        
        # Negative values should raise ValueError
        with self.assertRaises(ValueError):
            sort(-10, 10, 10, 10)
            
        with self.assertRaises(ValueError):
            sort(10, -10, 10, 10)
            
        with self.assertRaises(ValueError):
            sort(10, 10, -10, 10)
            
        with self.assertRaises(ValueError):
            sort(10, 10, 10, -10)
    
    def test_real_world_examples(self):
        """Test with realistic package examples."""
        # Small envelope
        self.assertEqual(sort(25, 15, 0.5, 0.1), "STANDARD")
        
        # Standard shipping box
        self.assertEqual(sort(30, 20, 15, 2), "STANDARD")
        
        # Large appliance box - still standard (volume: 576,000 < 1M, dimensions < 150)
        self.assertEqual(sort(80, 60, 120, 15), "STANDARD")
        
        # Heavy machinery part - heavy but compact
        self.assertEqual(sort(40, 30, 20, 25), "SPECIAL")
        
        # Industrial equipment - both bulky and heavy
        self.assertEqual(sort(180, 120, 100, 45), "REJECTED")
        
        # Furniture package - bulky due to one large dimension
        self.assertEqual(sort(200, 15, 8, 12), "SPECIAL")


def run_comprehensive_tests():
    """Run all tests and display detailed results."""
    print("=== Running Comprehensive Package Sorter Tests ===\n")
    
    # Create test suite
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestPackageSorter)
    
    # Run tests with detailed output
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Display summary
    print(f"\n=== TEST SUMMARY ===")
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.wasSuccessful():
        print("✅ ALL TESTS PASSED!")
    else:
        print("❌ Some tests failed!")
        
    return result.wasSuccessful()


if __name__ == "__main__":
    run_comprehensive_tests()