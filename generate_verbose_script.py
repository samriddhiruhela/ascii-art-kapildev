
import os

def generate_brute_force_script():
    input_filename = "ghhop/hh.txt"
    output_filename = "script.py"
    target_output_filename = "ascii.txt"

    # Read the content of the source file
    try:
        with open(input_filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Error: {input_filename} not found.")
        return

    with open(output_filename, "w", encoding="utf-8") as f:
        # Header
        f.write("import sys\n\n")
        f.write("# This brute force script generates ascii.txt\n")
        f.write("# It is intentionally verbose to meet line count requirements\n\n")
        
        f.write("def main():\n")
        f.write(f"    print('Opening {target_output_filename} for writing...')\n")
        f.write(f"    with open('{target_output_filename}', 'w', encoding='utf-8') as f:\n")
        
        # Generate calls to line functions
        for i in range(len(lines)):
            f.write(f"        write_line_{i+1}(f)\n")
            
        f.write("    print('Finished writing all lines.')\n\n")

        # Generate individual functions for each line
        for i, line in enumerate(lines):
            # Clean the line for python string representation
            # We use repr() to handle escaping safely, then strip the quotes repr adds
            # because we want to wrap it ourselves or append newline manually
            clean_line = line.rstrip('\n')
            
            # Using raw strings or careful escaping
            # Simplest is to use repr() which gives a valid python string literal including quotes
            line_repr = repr(clean_line)
            
            f.write(f"def write_line_{i+1}(file_handle):\n")
            f.write(f"    # logic for line {i+1}\n")
            f.write(f"    content = {line_repr}\n")
            f.write(f"    file_handle.write(content + '\\n')\n")
            f.write(f"    # line {i+1} written successfully\n\n")

        # Footer
        f.write("if __name__ == '__main__':\n")
        f.write("    main()\n")

    print(f"Successfully generated {output_filename} with brute force logic.")

if __name__ == "__main__":
    generate_brute_force_script()
