# Simple File Converter

A command-line utility to convert between different file formats with ease.

## Features

- **CSV to JSON**: Convert comma-separated values to JSON format
- **JSON to CSV**: Convert JSON arrays to CSV format
- **Text Case Conversion**: Transform text files to uppercase, lowercase, or title case
- **Error Handling**: Comprehensive error messages and validation
- **Unicode Support**: Proper handling of UTF-8 encoded files

## Installation

1. Clone this repository:
   ```bash
   git clone <your-repo-url>
   cd my-new-repo
   ```

2. Make sure you have Python 3.6+ installed:
   ```bash
   python --version
   ```

3. Make the script executable (optional):
   ```bash
   chmod +x file_converter.py
   ```

## Usage

### Basic Syntax
```bash
python file_converter.py <conversion_type> <input_file> <output_file>
```

### Supported Conversion Types

| Conversion Type | Description | Example |
|----------------|-------------|---------|
| `csv_to_json` | Convert CSV to JSON | `python file_converter.py csv_to_json data.csv data.json` |
| `json_to_csv` | Convert JSON to CSV | `python file_converter.py json_to_csv data.json data.csv` |
| `uppercase` | Convert text to uppercase | `python file_converter.py uppercase text.txt UPPER.txt` |
| `lowercase` | Convert text to lowercase | `python file_converter.py lowercase TEXT.txt lower.txt` |
| `title_case` | Convert text to title case | `python file_converter.py title_case text.txt Title.txt` |

### Examples

1. **Convert a CSV file to JSON:**
   ```bash
   python file_converter.py csv_to_json employees.csv employees.json
   ```

2. **Convert JSON data to CSV:**
   ```bash
   python file_converter.py json_to_csv products.json products.csv
   ```

3. **Convert text to uppercase:**
   ```bash
   python file_converter.py uppercase story.txt STORY.txt
   ```

4. **Get help:**
   ```bash
   python file_converter.py --help
   ```

5. **Check version:**
   ```bash
   python file_converter.py --version
   ```

## File Format Requirements

### CSV to JSON
- Input: Valid CSV file with headers
- Output: JSON array of objects

### JSON to CSV
- Input: JSON file containing an array of objects
- All objects should have the same structure
- Output: CSV file with headers

### Text Conversions
- Input: Any text file (UTF-8 encoded)
- Output: Text file with transformed case

## Error Handling

The application provides clear error messages for common issues:
- File not found
- Invalid file formats
- Permission errors
- Invalid JSON structure

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is open source and available under the MIT License.

## Changelog

### v1.0.0
- Initial release
- Support for CSV ↔ JSON conversion
- Text case conversion utilities
- Command-line interface
- Error handling and validation