#!/usr/bin/env python3
"""
Test script to verify Health Analyzer installation.

This script tests:
1. Module imports
2. Configuration loading
3. Basic functionality
"""

import sys
import traceback

def test_imports():
    """Test that all modules can be imported."""
    print("Testing imports...")
    
    try:
        import health_analyzer
        print("✓ health_analyzer package imported")
        
        from health_analyzer.config import config
        print("✓ config module imported")
        
        from health_analyzer.models import CompanyData, AnalysisResult
        print("✓ models module imported")
        
        from health_analyzer.utils import setup_logging
        print("✓ utils module imported")
        
        from health_analyzer.crawler import WebCrawler
        print("✓ crawler module imported")
        
        from health_analyzer.slimmer import TextSlimmer
        print("✓ slimmer module imported")
        
        from health_analyzer.analyzer import TableAnalyzer
        print("✓ analyzer module imported")
        
        from health_analyzer.cli import cli
        print("✓ cli module imported")
        
        return True
        
    except Exception as e:
        print(f"✗ Import failed: {e}")
        traceback.print_exc()
        return False


def test_models():
    """Test that data models work correctly."""
    print("\nTesting data models...")
    
    try:
        from health_analyzer.models import CompanyData, AnalysisResult
        
        # Test CompanyData
        company = CompanyData(
            name="Test Company",
            url="https://example.com",
            domain="example.com"
        )
        print(f"✓ CompanyData created: {company.name}")
        
        # Test AnalysisResult
        result = AnalysisResult(company_name="Test Company")
        headers = result.get_csv_headers()
        print(f"✓ AnalysisResult created with {len(headers)} fields")
        
        return True
        
    except Exception as e:
        print(f"✗ Model test failed: {e}")
        traceback.print_exc()
        return False


def test_config():
    """Test configuration loading."""
    print("\nTesting configuration...")
    
    try:
        from health_analyzer.config import config
        
        print(f"✓ Output directory: {config.output_dir}")
        print(f"✓ Max pages per company: {config.max_pages_per_company}")
        print(f"✓ Ollama URL: {config.ollama_base_url}")
        print(f"✓ Ollama model: {config.ollama_model}")
        
        # Test vocabularies
        print(f"✓ Data types vocabulary: {len(config.data_types_vocabulary)} items")
        print(f"✓ Data categories: {len(config.data_categories)} items")
        
        return True
        
    except Exception as e:
        print(f"✗ Config test failed: {e}")
        traceback.print_exc()
        return False


def test_cli():
    """Test CLI module."""
    print("\nTesting CLI...")
    
    try:
        from health_analyzer.cli import cli
        print("✓ CLI module loaded successfully")
        return True
        
    except Exception as e:
        print(f"✗ CLI test failed: {e}")
        traceback.print_exc()
        return False


def main():
    """Run all tests."""
    print("Health Analyzer Installation Test")
    print("=" * 40)
    
    tests = [
        test_imports,
        test_models,
        test_config,
        test_cli
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 40)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print("🎉 All tests passed! Installation looks good.")
        return 0
    else:
        print("❌ Some tests failed. Check the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())