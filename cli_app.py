#!/usr/bin/env python3
"""
JSON Comparator CLI Application
Command-line interface for comparing and merging JSON files.
"""

import argparse
import sys
import os
from json_comparator import JSONComparator


def print_banner():
    """Print application banner."""
    print("=" * 70)
    print("JSON COMPARATOR & MERGER - CLI")
    print("=" * 70)
    print()


def compare_command(args):
    """
    Execute the compare command.
    
    Args:
        args: Parsed command-line arguments
    """
    comparator = JSONComparator()
    
    try:
        print(f"Loading {args.file1}...")
        file1_data = comparator.load_json_file(args.file1)
        
        print(f"Loading {args.file2}...")
        file2_data = comparator.load_json_file(args.file2)
        
        print("Comparing files...")
        results = comparator.compare_files(file1_data, file2_data)
        
        # Display results
        print("\n" + "=" * 70)
        print("COMPARISON RESULTS")
        print("=" * 70)
        print(f"\nTotal records in File 1: {len(file1_data)}")
        print(f"Total records in File 2: {len(file2_data)}")
        print(f"\nRecords only in File 1: {len(results['file1_unique'])}")
        print(f"Records only in File 2: {len(results['file2_unique'])}")
        print(f"Common records (duplicates): {len(results['common_records'])}")
        
        if args.verbose:
            if results['file1_unique']:
                print("\nSample unique records from File 1 (first 3):")
                for i, record in enumerate(results['file1_unique'][:3], 1):
                    print(f"  {i}. {str(record)[:100]}...")
            
            if results['file2_unique']:
                print("\nSample unique records from File 2 (first 3):")
                for i, record in enumerate(results['file2_unique'][:3], 1):
                    print(f"  {i}. {str(record)[:100]}...")
            
            if results['common_records']:
                print("\nSample duplicate records (first 3):")
                for i, record in enumerate(results['common_records'][:3], 1):
                    print(f"  {i}. {str(record)[:100]}...")
        
        print("\n" + "=" * 70)
        print("✓ Comparison completed successfully")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error during comparison: {e}", file=sys.stderr)
        sys.exit(1)


def merge_command(args):
    """
    Execute the merge command.
    
    Args:
        args: Parsed command-line arguments
    """
    comparator = JSONComparator()
    
    try:
        print(f"Loading {args.file1}...")
        file1_data = comparator.load_json_file(args.file1)
        
        print(f"Loading {args.file2}...")
        file2_data = comparator.load_json_file(args.file2)
        
        print("Merging files...")
        merged_data, stats = comparator.merge_files(file1_data, file2_data)
        
        print(f"Saving merged file to {args.output}...")
        comparator.save_json_file(merged_data, args.output)
        
        # Display results
        print("\n" + "=" * 70)
        print("MERGE RESULTS")
        print("=" * 70)
        print(f"\nTotal records in File 1: {stats['file1_total']}")
        print(f"Total records in File 2: {stats['file2_total']}")
        print(f"Duplicates removed: {stats['duplicates_removed']}")
        print(f"Unique records in merged file: {stats['unique_records']}")
        print(f"\nMerged file saved to: {args.output}")
        
        print("\n" + "=" * 70)
        print("✓ Merge completed successfully")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error during merge: {e}", file=sys.stderr)
        sys.exit(1)


def compare_and_merge_command(args):
    """
    Execute both compare and merge commands.
    
    Args:
        args: Parsed command-line arguments
    """
    comparator = JSONComparator()
    
    try:
        print(f"Loading {args.file1}...")
        file1_data = comparator.load_json_file(args.file1)
        
        print(f"Loading {args.file2}...")
        file2_data = comparator.load_json_file(args.file2)
        
        print("Comparing files...")
        results = comparator.compare_files(file1_data, file2_data)
        
        print("Merging files...")
        merged_data, stats = comparator.merge_files(file1_data, file2_data)
        
        print(f"Saving merged file to {args.output}...")
        comparator.save_json_file(merged_data, args.output)
        
        # Generate and save report
        report = comparator.generate_report(results, stats)
        report_path = args.output.replace('.json', '_report.txt')
        
        print(f"Saving report to {report_path}...")
        comparator.save_report(report, report_path)
        
        # Display report
        print("\n" + report)
        
        print(f"\nMerged file saved to: {args.output}")
        print(f"Report saved to: {report_path}")
        print("\n" + "=" * 70)
        print("✓ Compare and merge completed successfully")
        
    except FileNotFoundError as e:
        print(f"✗ Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"✗ Error during operation: {e}", file=sys.stderr)
        sys.exit(1)


def main():
    """Main entry point for CLI application."""
    parser = argparse.ArgumentParser(
        description='JSON Comparator & Merger - Compare and merge JSON files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Compare two JSON files
  python cli_app.py compare file1.json file2.json
  
  # Compare with verbose output
  python cli_app.py compare file1.json file2.json -v
  
  # Merge two JSON files
  python cli_app.py merge file1.json file2.json -o merged.json
  
  # Compare and merge in one operation
  python cli_app.py compare-merge file1.json file2.json -o merged.json
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Compare command
    compare_parser = subparsers.add_parser('compare', help='Compare two JSON files')
    compare_parser.add_argument('file1', help='First JSON file')
    compare_parser.add_argument('file2', help='Second JSON file')
    compare_parser.add_argument('-v', '--verbose', action='store_true',
                               help='Show detailed comparison results')
    
    # Merge command
    merge_parser = subparsers.add_parser('merge', help='Merge two JSON files')
    merge_parser.add_argument('file1', help='First JSON file')
    merge_parser.add_argument('file2', help='Second JSON file')
    merge_parser.add_argument('-o', '--output', required=True,
                             help='Output file path for merged JSON')
    
    # Compare and merge command
    compare_merge_parser = subparsers.add_parser('compare-merge',
                                                 help='Compare and merge two JSON files')
    compare_merge_parser.add_argument('file1', help='First JSON file')
    compare_merge_parser.add_argument('file2', help='Second JSON file')
    compare_merge_parser.add_argument('-o', '--output', required=True,
                                     help='Output file path for merged JSON')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        sys.exit(1)
    
    print_banner()
    
    # Execute appropriate command
    if args.command == 'compare':
        compare_command(args)
    elif args.command == 'merge':
        merge_command(args)
    elif args.command == 'compare-merge':
        compare_and_merge_command(args)


if __name__ == "__main__":
    main()

# Made with Bob
