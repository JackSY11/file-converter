#!/usr/bin/env python3
"""
Simple File Converter Application

A command-line utility to convert between different file formats.
Supports CSV to JSON, JSON to CSV, text case conversions, and more.
"""

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Dict, Any, List


class FileConverter:
    """Main file converter class with support for multiple format conversions."""
    
    def __init__(self):
        self.supported_conversions = {
            'csv_to_json': self.csv_to_json,
            'json_to_csv': self.json_to_csv,
            'uppercase': self.text_to_uppercase,
            'lowercase': self.text_to_lowercase,
            'title_case': self.text_to_title_case,
        }
    
    def csv_to_json(self, input_file: str, output_file: str) -> None:
        """Convert CSV file to JSON format."""
        try:
            data = []
            with open(input_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)
            
            with open(output_file, 'w', encoding='utf-8') as jsonfile:
                json.dump(data, jsonfile, indent=2, ensure_ascii=False)
            
            print(f"✅ Successfully converted {input_file} to {output_file}")
            
        except Exception as e:
            print(f"❌ Error converting CSV to JSON: {e}")
            sys.exit(1)
    
    def json_to_csv(self, input_file: str, output_file: str) -> None:
        """Convert JSON file to CSV format."""
        try:
            with open(input_file, 'r', encoding='utf-8') as jsonfile:
                data = json.load(jsonfile)
            
            if not isinstance(data, list) or not data:
                raise ValueError("JSON file must contain a list of objects")
            
            # Get fieldnames from the first object
            fieldnames = list(data[0].keys())
            
            with open(output_file, 'w', encoding='utf-8', newline='') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(data)
            
            print(f"✅ Successfully converted {input_file} to {output_file}")
            
        except Exception as e:
            print(f"❌ Error converting JSON to CSV: {e}")
            sys.exit(1)
    
    def text_to_uppercase(self, input_file: str, output_file: str) -> None:
        """Convert text file to uppercase."""
        self._convert_text_case(input_file, output_file, str.upper)
    
    def text_to_lowercase(self, input_file: str, output_file: str) -> None:
        """Convert text file to lowercase."""
        self._convert_text_case(input_file, output_file, str.lower)
    
    def text_to_title_case(self, input_file: str, output_file: str) -> None:
        """Convert text file to title case."""
        self._convert_text_case(input_file, output_file, str.title)
    
    def _convert_text_case(self, input_file: str, output_file: str, transform_func) -> None:
        """Helper method to convert text case using the provided transform function."""
        try:
            with open(input_file, 'r', encoding='utf-8') as infile:
                content = infile.read()
            
            transformed_content = transform_func(content)
            
            with open(output_file, 'w', encoding='utf-8') as outfile:
                outfile.write(transformed_content)
            
            print(f"✅ Successfully converted {input_file} to {output_file}")
            
        except Exception as e:
            print(f"❌ Error converting text case: {e}")
            sys.exit(1)
    
    def convert(self, conversion_type: str, input_file: str, output_file: str) -> None:
        """Main conversion method."""
        if conversion_type not in self.supported_conversions:
            print(f"❌ Unsupported conversion type: {conversion_type}")
            print(f"Supported types: {', '.join(self.supported_conversions.keys())}")
            sys.exit(1)
        
        # Check if input file exists
        if not Path(input_file).exists():
            print(f"❌ Input file does not exist: {input_file}")
            sys.exit(1)
        
        # Call the appropriate conversion method
        self.supported_conversions[conversion_type](input_file, output_file)


def main():
    """Main CLI interface."""
    parser = argparse.ArgumentParser(
        description="Simple File Converter - Convert between different file formats",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Supported conversion types:
  csv_to_json    Convert CSV file to JSON format
  json_to_csv    Convert JSON file to CSV format
  uppercase      Convert text file to uppercase
  lowercase      Convert text file to lowercase
  title_case     Convert text file to title case

Examples:
  python file_converter.py csv_to_json data.csv data.json
  python file_converter.py uppercase text.txt TEXT_UPPER.txt
  python file_converter.py json_to_csv data.json data.csv
        """
    )
    
    parser.add_argument(
        'conversion_type',
        help='Type of conversion to perform'
    )
    
    parser.add_argument(
        'input_file',
        help='Path to the input file'
    )
    
    parser.add_argument(
        'output_file',
        help='Path to the output file'
    )
    
    parser.add_argument(
        '--version',
        action='version',
        version='File Converter v1.0.0'
    )
    
    args = parser.parse_args()
    
    # Create converter and perform conversion
    converter = FileConverter()
    converter.convert(args.conversion_type, args.input_file, args.output_file)


if __name__ == '__main__':
    main()