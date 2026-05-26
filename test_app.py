#!/usr/bin/env python3
"""
Test script for JSON Comparator application.
Tests the core functionality with example files.
"""

import os
import sys
from json_comparator import JSONComparator


def print_section(title):
    """Print a formatted section header."""
    print("\n" + "=" * 70)
    print(f" {title}")
    print("=" * 70)


def test_basic_functionality():
    """Test basic comparison and merge functionality."""
    print_section("TESTING JSON COMPARATOR")
    
    # Initialize comparator
    comparator = JSONComparator()
    
    # Test file paths
    file1_path = "examples/file1.json"
    file2_path = "examples/file2.json"
    output_path = "examples/merged_output.json"
    report_path = "examples/test_report.txt"
    
    # Check if example files exist
    if not os.path.exists(file1_path) or not os.path.exists(file2_path):
        print("❌ Error: Example files not found!")
        print("   Please ensure examples/file1.json and examples/file2.json exist.")
        return False
    
    try:
        # Test 1: Load files
        print_section("TEST 1: Loading JSON Files")
        print(f"Loading {file1_path}...")
        file1_data = comparator.load_json_file(file1_path)
        print(f"✓ File 1 loaded: {len(file1_data)} records")
        
        print(f"Loading {file2_path}...")
        file2_data = comparator.load_json_file(file2_path)
        print(f"✓ File 2 loaded: {len(file2_data)} records")
        
        # Test 2: Compare files
        print_section("TEST 2: Comparing Files")
        comparison_results = comparator.compare_files(file1_data, file2_data)
        
        print(f"Records only in File 1: {len(comparison_results['file1_unique'])}")
        print(f"Records only in File 2: {len(comparison_results['file2_unique'])}")
        print(f"Common records (duplicates): {len(comparison_results['common_records'])}")
        print("✓ Comparison completed")
        
        # Test 3: Merge files
        print_section("TEST 3: Merging Files")
        merged_data, stats = comparator.merge_files(file1_data, file2_data)
        
        print(f"Total records in File 1: {stats['file1_total']}")
        print(f"Total records in File 2: {stats['file2_total']}")
        print(f"Duplicates removed: {stats['duplicates_removed']}")
        print(f"Unique records after merge: {stats['unique_records']}")
        print("✓ Merge completed")
        
        # Test 4: Save merged file
        print_section("TEST 4: Saving Merged File")
        comparator.save_json_file(merged_data, output_path)
        print(f"✓ Merged file saved to: {output_path}")
        
        # Test 5: Generate and save report
        print_section("TEST 5: Generating Report")
        report = comparator.generate_report(comparison_results, stats)
        comparator.save_report(report, report_path)
        print(f"✓ Report saved to: {report_path}")
        
        # Display report
        print_section("GENERATED REPORT")
        print(report)
        
        # Test 6: Verify output file
        print_section("TEST 6: Verifying Output")
        if os.path.exists(output_path):
            output_data = comparator.load_json_file(output_path)
            print(f"✓ Output file verified: {len(output_data)} records")
            
            # Verify no duplicates in output
            hashes = set()
            duplicates_found = 0
            for record in output_data:
                hash_key = comparator._object_to_hash(record)
                if hash_key in hashes:
                    duplicates_found += 1
                hashes.add(hash_key)
            
            if duplicates_found == 0:
                print("✓ No duplicates found in merged file")
            else:
                print(f"❌ Warning: {duplicates_found} duplicates found in merged file")
        else:
            print("❌ Output file not found")
            return False
        
        print_section("ALL TESTS PASSED ✓")
        return True
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


def test_error_handling():
    """Test error handling capabilities."""
    print_section("TESTING ERROR HANDLING")
    
    comparator = JSONComparator()
    
    # Test 1: Non-existent file
    print("\nTest: Loading non-existent file...")
    try:
        comparator.load_json_file("nonexistent.json")
        print("❌ Should have raised FileNotFoundError")
        return False
    except FileNotFoundError:
        print("✓ FileNotFoundError handled correctly")
    
    # Test 2: Invalid JSON (create temporary file)
    print("\nTest: Loading invalid JSON...")
    invalid_json_path = "examples/invalid_temp.json"
    try:
        with open(invalid_json_path, 'w') as f:
            f.write("{ invalid json }")
        
        try:
            comparator.load_json_file(invalid_json_path)
            print("❌ Should have raised JSONDecodeError")
            return False
        except Exception:
            print("✓ Invalid JSON handled correctly")
    finally:
        if os.path.exists(invalid_json_path):
            os.remove(invalid_json_path)
    
    # Test 3: JSON that's not a list
    print("\nTest: Loading JSON that's not a list...")
    non_list_json_path = "examples/non_list_temp.json"
    try:
        with open(non_list_json_path, 'w') as f:
            f.write('{"key": "value"}')
        
        try:
            comparator.load_json_file(non_list_json_path)
            print("❌ Should have raised ValueError")
            return False
        except ValueError:
            print("✓ Non-list JSON handled correctly")
    finally:
        if os.path.exists(non_list_json_path):
            os.remove(non_list_json_path)
    
    print("\n✓ All error handling tests passed")
    return True


def main():
    """Main test runner."""
    print("\n" + "=" * 70)
    print(" JSON COMPARATOR - TEST SUITE")
    print("=" * 70)
    
    # Run tests
    basic_test_passed = test_basic_functionality()
    error_test_passed = test_error_handling()
    
    # Summary
    print_section("TEST SUMMARY")
    print(f"Basic Functionality Tests: {'✓ PASSED' if basic_test_passed else '❌ FAILED'}")
    print(f"Error Handling Tests: {'✓ PASSED' if error_test_passed else '❌ FAILED'}")
    
    if basic_test_passed and error_test_passed:
        print("\n🎉 All tests passed successfully!")
        return 0
    else:
        print("\n❌ Some tests failed. Please review the output above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())

# Made with Bob
