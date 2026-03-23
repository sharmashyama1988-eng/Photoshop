import os
import re

def binary_replace(filepath, mapping):
    print(f"Processing {filepath}...")
    try:
        with open(filepath, 'rb') as f:
            content = f.read()

        modified = False
        new_content = bytearray(content)
        
        # Sort mapping by length of original key (longest first) to avoid partial replacements
        sorted_keys = sorted(mapping.keys(), key=len, reverse=True)
        
        for original in sorted_keys:
            replacement = mapping[original]
            if len(original) != len(replacement):
                print(f"  Error: Length mismatch for {original} ({len(original)} vs {len(replacement)}). Skipping.")
                continue
            
            idx = 0
            while True:
                idx = new_content.find(original, idx)
                if idx == -1:
                    break
                
                print(f"  Replacing at {idx}: {original} -> {replacement}")
                new_content[idx:idx+len(original)] = replacement
                idx += len(original)
                modified = True
        
        if modified:
            with open(filepath, 'wb') as f:
                f.write(new_content)
            print(f"  Updated.")
        else:
            print(f"  No changes.")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    # We work on the files that have already been partially debranded.
    # Current state of setup.ins involves 'Satya' and 'Studio   '.
    
    # We want to change paths like 'Satya\Studio    7.0' to 'Satya Studio'
    # 'Adobe\Photoshop 7.0' (19 chars) -> 'Satya Studio       ' (19 chars)
    # 'Adobe Photoshop 7.0' (19 chars) -> 'Satya Studio 7.0   ' (19 chars)
    
    mapping = {
        # Installation Paths and Registry Keys
        # "Satya\Studio    7.0" (19) -> "Satya Studio       " (19)
        b"Satya\\Studio    7.0": b"Satya Studio       ", 
        # "Satya\Studio   \7.0" (19?) Let's check: 5+1+9+1+3 = 19.
        b"Satya\\Studio   \\7.0": b"Satya Studio       ", 
        
        # Software\Satya\Studio   \7.0 (28) -> Software\Satya Studio       (28)
        b"Software\\Satya\\Studio   \\7.0": b"Software\\Satya Studio       ", 
        
        # Publisher (19)
        b"Satya Systems, Inc.": b"Satya Studio       ",
    }
    
    # Also check for any remaining Adobe/Photoshop in case they was missed
    # (though debrand.py should have caught them)
    
    target_files = ["setup.ins", "SETUP.INI", "Abcpy.ini", "DATA.TAG"]
    workspace = r"d:\Desktop\Adobe_Photoshop_7\Photoshop"
    
    for filename in target_files:
        binary_replace(os.path.join(workspace, filename), mapping)
