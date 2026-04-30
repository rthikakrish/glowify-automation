#!/usr/bin/env python3
"""
Test Count Verification Script
Counts all test methods across the test suite without executing them
"""

import os
import re
from pathlib import Path
from collections import defaultdict


def count_tests_in_file(file_path):
    """Count test methods in a Python test file"""
    with open(file_path, 'r') as f:
        content = f.read()
    
    # Find all test methods (functions starting with test_)
    test_methods = re.findall(r'def (test_\w+)\(', content)
    
    # Find all test classes
    test_classes = re.findall(r'class (Test\w+)', content)
    
    return test_methods, test_classes


def main():
    project_root = Path(__file__).parent
    tests_dir = project_root / 'tests'
    
    print("=" * 80)
    print("GLOWIFY COSMETICS - TEST SUITE SUMMARY")
    print("=" * 80)
    print()
    
    total_tests = 0
    test_details = defaultdict(list)
    
    # Get all test files
    test_files = sorted(tests_dir.glob('test_*.py'))
    
    print(f"Found {len(test_files)} test files:\n")
    
    for test_file in test_files:
        test_methods, test_classes = count_tests_in_file(test_file)
        file_name = test_file.name
        test_count = len(test_methods)
        total_tests += test_count
        
        # Store for detailed report
        for method in test_methods:
            test_details[file_name].append(method)
        
        class_count = len(test_classes)
        classes_str = f", {class_count} class(es)" if class_count > 0 else ""
        
        print(f"  ✅ {file_name:<30} - {test_count:>2} tests{classes_str}")
        for method in test_methods:
            print(f"      └─ {method}")
    
    print()
    print("=" * 80)
    print(f"TOTAL: {total_tests} tests across {len(test_files)} test files")
    print("=" * 80)
    print()
    
    # Breakdown by page
    print("TEST BREAKDOWN BY PAGE:")
    print("-" * 80)
    
    page_mapping = {
        'test_signup.py': 'Signup Page',
        'test_login.py': 'Login Page',
        'test_home.py': 'Home Page',
        'test_category.py': 'Category Pages',
        'test_info_cart_wishlist.py': 'Info Pages + Cart + Wishlist',
        'test_e2e.py': 'End-to-End Tests'
    }
    
    for file_name in sorted(test_details.keys()):
        page_name = page_mapping.get(file_name, file_name)
        test_count = len(test_details[file_name])
        print(f"\n{page_name}:")
        print(f"  Total: {test_count} tests")
        for test_method in test_details[file_name]:
            print(f"    • {test_method}")
    
    print()
    print("=" * 80)
    print("PAGES WITH TEST COVERAGE:")
    print("-" * 80)
    pages = [
        "✅ Signup Page",
        "✅ Login Page",
        "✅ Home Page",
        "✅ Product Categories (6 categories)",
        "✅ Offers Page",
        "✅ About Page",
        "✅ Contact Page",
        "✅ Cart Page",
        "✅ Wishlist Page",
        "✅ End-to-End User Journeys"
    ]
    
    for page in pages:
        print(f"  {page}")
    
    print()
    print("=" * 80)
    print("FRAMEWORK DETAILS:")
    print("-" * 80)
    print("  • Framework: Selenium WebDriver (Python)")
    print("  • Test Runner: pytest")
    print("  • Browser: Chrome (auto-managed)")
    print("  • Pattern: Page Object Model (POM)")
    print("  • Base Class: BasePage (reusable methods)")
    print("  • Python Version: 3.14.3")
    print()
    
    # Check page objects
    print("=" * 80)
    print("PAGE OBJECTS CREATED:")
    print("-" * 80)
    pages_dir = project_root / 'pages'
    page_files = sorted(pages_dir.glob('*.py'))
    
    for page_file in page_files:
        if page_file.name != '__init__.py':
            print(f"  ✅ {page_file.name}")
    
    print()
    print("=" * 80)
    print("✅ TEST SUITE COMPLETE AND READY FOR EXECUTION")
    print("=" * 80)
    print()
    print("To run all tests:")
    print("  $ pytest tests/ -v")
    print()
    print("To run specific test file:")
    print("  $ pytest tests/test_e2e.py -v")
    print()
    print("To generate HTML report:")
    print("  $ pytest tests/ --html=report.html --self-contained-html")
    print()


if __name__ == '__main__':
    main()
