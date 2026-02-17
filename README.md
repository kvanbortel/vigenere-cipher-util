# Text Columnizer

A Python utility for analyzing and organizing text data, particularly useful for cryptanalysis and frequency analysis of encrypted texts (such as those encrypted with Vigenère ciphers).

## Features

- **Text Columnization**: Arrange stripped text into a specified number of columns
- **Letter Frequency Analysis**: Calculate frequency of each letter (A-Z) per column
- **Index of Coincidence (IC)**: Calculate IC for text analysis and cipher detection
- **CSV Export**: Output data in CSV format for easy import into spreadsheets
- **File Output**: Save results to CSV files

## How to Use

### Running the Script

```bash
python text-columnizer.py
```

### Interactive Input

1. Enter the number of columns when prompted
2. Paste or type your text (press **Ctrl+Z** on Windows or **Ctrl+D** on Unix/Mac when done)
3. View the arranged columns and frequency analysis
4. Optionally save results to CSV files

### Example

```
Column Arranger for Spreadsheets
========================================
Enter number of columns: 5

Enter your text (can be multiple lines).
Press Ctrl+Z (Windows) when done:

HJFMRVHLIILVSPTCJESIP...
```

## Output

The script provides three main outputs displayed in the console:

1. **Total character count** (whitespace removed)
2. **Index of Coincidence value** - helps identify the type of cipher
3. **CSV Format Data** - arranged letters in columns, ready to paste into a spreadsheet
4. **Frequency Table** - count of each letter A-Z for each column

## Understanding the Results

### Index of Coincidence (IC)

IC values help determine if text is encrypted and estimate key length:

- **English text**: ~0.0656 (high IC indicates plaintext or short-key repetition)
- **Random/Vigenère (long key)**: ~0.0385 (low IC indicates strong encryption)

For Vigenère ciphers with short keys, the IC will be higher because repeated key portions create frequency patterns.

### CSV Output

The columnized output can be pasted directly into Excel, Google Sheets, or other spreadsheet applications for visual analysis and pattern observation.

### Frequency Table

Shows the count of each letter (A-Z) in each column, useful for:
- Identifying letter patterns
- Comparing columns for encryption anomalies
- Supporting manual or statistical cryptanalysis

## File Outputs

When you choose to save results, two files are created in the same directory:

- **columns_output.csv** - The arranged letter columns
- **frequency_table.csv** - The letter frequency analysis

## Requirements

- Python 3.7+
- Built-in libraries only (no external dependencies)

