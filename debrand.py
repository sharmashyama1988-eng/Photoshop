import os
import re

def binary_replace(filepath, mapping):
    """
    Safely replaces strings in a binary file.
    mapping: dict of {original_bytes: replacement_bytes}
    replacement_bytes must be same length as original_bytes.
    """
    print(f"Processing {filepath}...")
    try:
        with open(filepath, 'rb') as f:
            content = f.read()

        modified = False
        new_content = bytearray(content)
        
        for original, replacement in mapping.items():
            if len(original) != len(replacement):
                print(f"Error: Replacement length mismatch for {original}. Skipping.")
                continue
            
            # Find all occurrences
            idx = 0
            while True:
                idx = new_content.find(original, idx)
                if idx == -1:
                    break
                
                print(f"  Replacing {original} at offset {idx}")
                new_content[idx:idx+len(original)] = replacement
                idx += len(original)
                modified = True
        
        if modified:
            # Create a backup
            backup_path = filepath + ".bak"
            if not os.path.exists(backup_path):
                import shutil
                shutil.copy2(filepath, backup_path)
                print(f"  Backup created: {backup_path}")
            
            with open(filepath, 'wb') as f:
                f.write(new_content)
            print(f"  File updated.")
        else:
            print(f"  No matches found.")
            
    except Exception as e:
        print(f"Error processing {filepath}: {e}")

if __name__ == "__main__":
    # Define the replacements as per constraints
    # Adobe (5) -> Satya (5)
    # Photoshop (9) -> Studio (6) + 3 padding
    # Padding: a single null terminator followed by spaces is safest for binary strings
    # But for simplicity, let's use the full length with space-padding if it's text-heavy
    # or nulls for strictly binary.
    
    replacements = {
        # Full product name (primary target)
        b"Adobe Photoshop 7.0": b"Satya Studio 7.0   ", # 19 -> 19
        b"Adobe Photoshop": b"Satya Studio   ",         # 15 -> 15
        
        # Individual brands
        b"Adobe": b"Satya",
        b"Photoshop": b"Studio   ",
        b"adobe": b"satya",
        b"photoshop": b"studio   ",
        
        # Link Neutering (Task 4) - find the 9-char 'adobe.com' first
        b"adobe.com": b"127.0.0.1",
        b"www.adobe.com": b"www.127.0.0.1",
        b"activation.adobe.com": b"activation.127.0.0.1",
        
        # If any URLs were caught by the 'adobe' -> 'satya' global replacement
        b"www.satya.com": b"www.127.0.0.1",
        b"satya.com": b"127.0.0.1",
    }
    
    # Files to process (from Task 1 scan)
    target_files = [
        "Abcpy.ini",
        "SETUP.INI",
        "setup.ins",
        "Setup.exe",
        "_Setup.dll",
        "DATA.TAG",
        "lang.dat",
        "layout.bin",
        "os.dat",
        "setup.lid"
    ]
    
    workspace = r"d:\Desktop\Adobe_Photoshop_7\Photoshop"
    
    for filename in target_files:
        filepath = os.path.join(workspace, filename)
        if os.path.exists(filepath):
            binary_replace(filepath, replacements)
        else:
            print(f"File not found: {filepath}")
