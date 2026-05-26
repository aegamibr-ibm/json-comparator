"""
JSON Comparator Module
Provides core functionality for comparing and merging JSON files.
"""

import json
import hashlib
from typing import List, Dict, Tuple, Any
from collections import defaultdict


class JSONComparator:
    """
    Class responsible for comparing and merging JSON files.
    Handles deep comparison of JSON objects and generates detailed reports.
    """
    
    def __init__(self):
        """Initialize the comparator with empty statistics."""
        self.stats = {
            'duplicates_removed': 0,
            'unique_records': 0,
            'file1_unique': 0,
            'file2_unique': 0,
            'common_records': 0
        }
    
    def _extract_items_from_nested_json(self, data: Any) -> List[Dict]:
        """
        Extract items array from nested JSON structure.
        Supports common patterns like data.chartData.items or data.items.
        
        Args:
            data: JSON data (can be dict or list)
            
        Returns:
            List of dictionaries
            
        Raises:
            ValueError: If no valid items array is found
        """
        # If already a list, return it
        if isinstance(data, list):
            return data
        
        # If not a dict, can't extract
        if not isinstance(data, dict):
            raise ValueError("JSON must be either a list or an object containing a list")
        
        # Try common nested patterns
        patterns = [
            ['data', 'chartData', 'items'],  # TechXchange format
            ['data', 'items'],
            ['chartData', 'items'],
            ['items'],
            ['results'],
            ['data'],
        ]
        
        for pattern in patterns:
            current = data
            try:
                for key in pattern:
                    if isinstance(current, dict) and key in current:
                        current = current[key]
                    else:
                        break
                else:
                    # Successfully navigated the path
                    if isinstance(current, list):
                        return current
            except (KeyError, TypeError):
                continue
        
        # If no pattern worked, raise error with helpful message
        raise ValueError(
            "Could not find items array in JSON. "
            "Supported formats:\n"
            "  - Direct array: [...]\n"
            "  - Nested: {\"data\": {\"chartData\": {\"items\": [...]}}}\n"
            "  - Nested: {\"data\": {\"items\": [...]}}\n"
            "  - Nested: {\"items\": [...]}"
        )
    
    def load_json_file(self, filepath: str) -> List[Dict]:
        """
        Load and parse a JSON file.
        Automatically detects and extracts items from nested structures.
        
        Args:
            filepath: Path to the JSON file
            
        Returns:
            List of dictionaries from the JSON file
            
        Raises:
            FileNotFoundError: If file doesn't exist
            json.JSONDecodeError: If JSON is invalid
            ValueError: If no valid items array is found
        """
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Extract items from nested structure or return list directly
            items = self._extract_items_from_nested_json(data)
            
            if not items:
                raise ValueError("JSON file contains an empty items array")
            
            return items
            
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {filepath}")
        except json.JSONDecodeError as e:
            raise json.JSONDecodeError(f"Invalid JSON in file {filepath}: {str(e)}", e.doc, e.pos)
    
    def _object_to_hash(self, obj: Any) -> str:
        """
        Convert a JSON object to a hash string for comparison.
        Uses sorted JSON string to ensure consistent hashing.
        
        Args:
            obj: JSON object (dict, list, or primitive)
            
        Returns:
            SHA256 hash of the object
        """
        # Convert object to sorted JSON string for consistent hashing
        json_str = json.dumps(obj, sort_keys=True, ensure_ascii=False)
        return hashlib.sha256(json_str.encode('utf-8')).hexdigest()
    
    def compare_files(self, file1_data: List[Dict], file2_data: List[Dict]) -> Dict:
        """
        Compare two JSON file contents and identify duplicates and unique records.
        
        Args:
            file1_data: Data from first JSON file
            file2_data: Data from second JSON file
            
        Returns:
            Dictionary containing comparison results with keys:
            - duplicates: List of duplicate records
            - file1_unique: Records only in file1
            - file2_unique: Records only in file2
            - common_records: Records present in both files
        """
        # Create hash maps for efficient comparison
        file1_hashes = {}
        file2_hashes = {}
        
        # Hash all records from file1
        for record in file1_data:
            hash_key = self._object_to_hash(record)
            file1_hashes[hash_key] = record
        
        # Hash all records from file2
        for record in file2_data:
            hash_key = self._object_to_hash(record)
            file2_hashes[hash_key] = record
        
        # Find common records (duplicates)
        common_hashes = set(file1_hashes.keys()) & set(file2_hashes.keys())
        common_records = [file1_hashes[h] for h in common_hashes]
        
        # Find unique records in each file
        file1_unique_hashes = set(file1_hashes.keys()) - set(file2_hashes.keys())
        file1_unique = [file1_hashes[h] for h in file1_unique_hashes]
        
        file2_unique_hashes = set(file2_hashes.keys()) - set(file1_hashes.keys())
        file2_unique = [file2_hashes[h] for h in file2_unique_hashes]
        
        return {
            'duplicates': common_records,
            'file1_unique': file1_unique,
            'file2_unique': file2_unique,
            'common_records': common_records
        }
    
    def merge_files(self, file1_data: List[Dict], file2_data: List[Dict]) -> Tuple[List[Dict], Dict]:
        """
        Merge two JSON files, removing duplicates and keeping unique records.
        
        Args:
            file1_data: Data from first JSON file
            file2_data: Data from second JSON file
            
        Returns:
            Tuple containing:
            - Merged list of unique records
            - Statistics dictionary
        """
        # Use hash set to track unique records
        unique_records = {}
        
        # Add all records from file1
        for record in file1_data:
            hash_key = self._object_to_hash(record)
            unique_records[hash_key] = record
        
        # Add records from file2 (duplicates will be skipped)
        duplicates_count = 0
        for record in file2_data:
            hash_key = self._object_to_hash(record)
            if hash_key in unique_records:
                duplicates_count += 1
            else:
                unique_records[hash_key] = record
        
        # Convert back to list
        merged_data = list(unique_records.values())
        
        # Calculate statistics
        self.stats = {
            'duplicates_removed': duplicates_count,
            'unique_records': len(merged_data),
            'file1_total': len(file1_data),
            'file2_total': len(file2_data),
            'file1_unique': len([r for r in file1_data if self._object_to_hash(r) not in 
                                [self._object_to_hash(r2) for r2 in file2_data]]),
            'file2_unique': len([r for r in file2_data if self._object_to_hash(r) not in 
                                [self._object_to_hash(r1) for r1 in file1_data]]),
            'common_records': duplicates_count
        }
        
        return merged_data, self.stats
    
    def save_json_file(self, data: List[Dict], filepath: str, indent: int = 2):
        """
        Save data to a JSON file with proper formatting.
        
        Args:
            data: List of dictionaries to save
            filepath: Output file path
            indent: JSON indentation level (default: 2)
        """
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=indent, ensure_ascii=False)
    
    def generate_report(self, comparison_results: Dict, stats: Dict) -> str:
        """
        Generate a detailed text report of the comparison and merge operation.
        
        Args:
            comparison_results: Results from compare_files()
            stats: Statistics from merge_files()
            
        Returns:
            Formatted report string
        """
        report = []
        report.append("=" * 70)
        report.append("JSON COMPARISON AND MERGE REPORT")
        report.append("=" * 70)
        report.append("")
        
        report.append("SUMMARY:")
        report.append(f"  Total records in File 1: {stats.get('file1_total', 0)}")
        report.append(f"  Total records in File 2: {stats.get('file2_total', 0)}")
        report.append(f"  Unique records after merge: {stats.get('unique_records', 0)}")
        report.append(f"  Duplicates removed: {stats.get('duplicates_removed', 0)}")
        report.append("")
        
        report.append("DETAILED ANALYSIS:")
        report.append(f"  Records only in File 1: {len(comparison_results['file1_unique'])}")
        report.append(f"  Records only in File 2: {len(comparison_results['file2_unique'])}")
        report.append(f"  Common records (duplicates): {len(comparison_results['common_records'])}")
        report.append("")
        
        # Show sample of unique records from each file
        if comparison_results['file1_unique']:
            report.append("SAMPLE UNIQUE RECORDS FROM FILE 1 (first 3):")
            for i, record in enumerate(comparison_results['file1_unique'][:3], 1):
                report.append(f"  {i}. {json.dumps(record, ensure_ascii=False)[:100]}...")
            report.append("")
        
        if comparison_results['file2_unique']:
            report.append("SAMPLE UNIQUE RECORDS FROM FILE 2 (first 3):")
            for i, record in enumerate(comparison_results['file2_unique'][:3], 1):
                report.append(f"  {i}. {json.dumps(record, ensure_ascii=False)[:100]}...")
            report.append("")
        
        if comparison_results['common_records']:
            report.append("SAMPLE DUPLICATE RECORDS (first 3):")
            for i, record in enumerate(comparison_results['common_records'][:3], 1):
                report.append(f"  {i}. {json.dumps(record, ensure_ascii=False)[:100]}...")
            report.append("")
        
        report.append("=" * 70)
        
        return "\n".join(report)
    
    def save_report(self, report: str, filepath: str):
        """
        Save the report to a text file.
        
        Args:
            report: Report string to save
            filepath: Output file path
        """
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(report)

# Made with Bob
