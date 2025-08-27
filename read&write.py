# read_write_challenge.py

def read_and_write(input_file, output_file):
    try:
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: make uppercase)
        modified_content = content.upper()

        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"✅ File '{input_file}' has been modified and saved as '{output_file}'.")
    
    except FileNotFoundError:
        print(f"❌ Error: The file '{input_file}' does not exist.")
    except IOError:
        print(f"❌ Error: Could not read or write files.")

# Example usage:
# read_and_write("input.txt", "output.txt")
