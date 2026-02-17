"""
Script to strip whitespace from text and arrange letters into columns
for easy import into spreadsheet applications.
"""

import math
import string


prob_set_three_text = """HJFMR VHLIL VSPTC JESIP PSOVO PBHWD IRHAS WWSOC MCHLI PIXYB BSJIV ICTOV AWSRX WSGPD IHWWI
RKDDT VTGWM KSPCA CAMCH LIWSE ZTBWM WOHFT SRTPG WMCUE PDBIS CVSVH SFERY XLGCY KWOWM CUYPP
FPCSF IEGMX VPQXS UQSYC HVCPB HEIZI RVHLJ DIRHB MWIAT EWIVI WWOHI HCJXW SIZTB MRVRV ILCRA
XHLMC JMILC JXWSQ IAORG WCPCW CYWTC JYHVI V"""


def arrange_into_columns(text: str, num_columns: int) -> list[list[str]]:
    """
    Takes text, removes whitespace, and arranges letters into specified number of columns.
    
    Args:
        text: Input text string
        num_columns: Number of columns to create
    
    Returns:
        List of rows, where each row is a list of values for each column
    """

    clean_text = ''.join(text.split())

    num_rows = math.ceil(len(clean_text) / num_columns)

    columns = [[] for _ in range(num_columns)]

    # Distribute letters into columns
    for i, char in enumerate(clean_text):
        col_index = i % num_columns
        columns[col_index].append(char)

    # Convert to rows for CSV output
    rows = []
    for row_index in range(num_rows):
        row = []
        for col in columns:
            if row_index < len(col):
                row.append(col[row_index])
            else:
                row.append('')  # Empty cell if column is shorter
        rows.append(row)

    return rows


def format_as_csv(rows: list[list[str]]) -> str:
    """Format rows as CSV string."""
    csv_lines = []
    for row in rows:
        csv_lines.append(','.join(row))
    return '\n'.join(csv_lines)


def calculate_letter_frequencies(columns: list[list[str]], num_columns: int) -> list[dict[str, int]]:
    """
    Calculate frequency of each letter A-Z for each column.
    
    Returns:
        List of dictionaries, one per column, with letter frequencies
    """

    frequencies = []

    for col_index in range(num_columns):
        # Initialize all letters A-Z with frequency 0
        freq_dict = {letter: 0 for letter in string.ascii_uppercase}

        # Count letters in this column
        for char in columns[col_index]:
            char_upper = char.upper()
            if char_upper in freq_dict:
                freq_dict[char_upper] += 1

        frequencies.append(freq_dict)

    return frequencies


def format_frequency_table(frequencies: list[dict[str, int]], num_columns: int) -> str:
    """
    Format frequency data as CSV with letters A-Z in rows and columns for each data column.
    """

    # Header row
    header = ['Letter'] + [f'Column {i+1}' for i in range(num_columns)]
    lines = [','.join(header)]

    # Data rows for each letter A-Z
    for letter in string.ascii_uppercase:
        row = [letter]
        for freq_dict in frequencies:
            row.append(str(freq_dict[letter]))
        lines.append(','.join(row))

    return '\n'.join(lines)

def calculate_index_of_coincidence(text: str) -> float:
    """
    Calculate the Index of Coincidence for a given text.
    
    The IC measures how likely it is that two randomly selected letters
    from the text are the same. For English text, IC ≈ 0.0656.
    For random text, IC ≈ 0.0385.
    
    Formula: IC = Σ(ni * (ni - 1)) / (N * (N - 1))
    where ni is the frequency of each letter and N is the total length
    """

    # Remove non-alphabetic characters and convert to uppercase
    clean = ''.join(c.upper() for c in text if c.isalpha())

    if len(clean) < 2:
        return 0.0

    # Count frequencies
    freq = {}
    for char in clean:
        if char in string.ascii_uppercase:
            freq[char] = freq.get(char, 0) + 1

    # Calculate IC
    N = len(clean)
    numerator = sum(ni * (ni - 1) for ni in freq.values())
    denominator = N * (N - 1)

    return numerator / denominator if denominator > 0 else 0.0


if __name__ == "__main__":
    # Get user input
    print("Column Arranger for Spreadsheets")
    print("=" * 40)
    
    num_columns = int(input("Enter number of columns: "))
    print("\nEnter your text (can be multiple lines).")
    print("Press Ctrl+D (Unix/Mac) or Ctrl+Z (Windows) when done:")
    print()

    # Read multi-line input
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass

    text = ' '.join(lines)

    # Process the text
    rows = arrange_into_columns(text, num_columns)

    # Calculate letter frequencies
    columns = [[] for _ in range(num_columns)]
    clean_text = ''.join(text.split())
    for i, char in enumerate(clean_text):
        col_index = i % num_columns
        columns[col_index].append(char)

    frequencies = calculate_letter_frequencies(columns, num_columns)

    overall_ic = calculate_index_of_coincidence(clean_text)

    # Display results
    print("\n" + "=" * 40)
    print(f"Total characters (excluding whitespace): {len(clean_text)}")
    print(f"Rows created: {len(rows)}")
    print("=" * 40)

    print("\nINDEX OF COINCIDENCE:")
    print("-" * 40)
    print(f"Overall IC: {overall_ic:.6f}")
    print("\nReference values:")
    print("  English text: 0.0656")
    print("  Random text:  0.0385")
    print("=" * 40)

    print("\nCOMMA-SEPARATED (CSV format - copy and paste into spreadsheet):")
    print("-" * 40)
    print(format_as_csv(rows))

    print("\n" + "=" * 40)
    print("LETTER FREQUENCY TABLE (A-Z for each column):")
    print("-" * 40)
    print(format_frequency_table(frequencies, num_columns))

    # Optionally save to file
    save = input("\n\nSave to files? (y/n): ").lower()
    if save == 'y':
        # Save the column data
        with open('columns_output.csv', 'w') as f:
            f.write(format_as_csv(rows))
        print("Saved columns to columns_output.csv")

        # Save the frequency table
        with open('frequency_table.csv', 'w') as f:
            f.write(format_frequency_table(frequencies, num_columns))
        print("Saved frequency table to frequency_table.csv")
