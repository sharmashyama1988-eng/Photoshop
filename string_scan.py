import os
import re
import sys

# Reconfigure stdout to use UTF-8 to avoid Unicode errors in Windows terminal
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def search_strings_in_file(filepath, search_terms):
    results = {}
    try:
        with open(filepath, 'rb') as f:
            content = f.read()
            for term in search_terms:
                matches = re.finditer(term.encode('ascii', errors='ignore'), content, re.IGNORECASE)
                for match in matches:
                    start = max(0, match.start() - 20)
                    end = min(len(content), match.end() + 20)
                    context = content[start:end].decode('ascii', errors='replace').replace('\n', ' ').replace('\r', ' ')
                    if term not in results:
                        results[term] = []
                    results[term].append(context)
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
    return results

def scan_directory(directory, search_terms):
    all_results = {}
    for root, dirs, files in os.walk(directory):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in ['.exe', '.dll', '.ini', '.txt', '.bin', '.dat', '.ins', '.lid']:
                filepath = os.path.join(root, file)
                print(f"Scanning {filepath}...")
                results = search_strings_in_file(filepath, search_terms)
                if results:
                    all_results[filepath] = results
    return all_results

if __name__ == "__main__":
    search_terms = ["Adobe", "Photoshop", "adobe.com"]
    # Add activation URLs
    search_terms.extend(["activate", "license", "register", "serial"])
    # Add URL-related patterns
    search_terms.extend(["http://", "https://", "www.", ".com/", ".php", ".cgi", ".asp"])
    
    scan_dir = r"d:\Desktop\Adobe_Photoshop_7\Photoshop"
    results = scan_directory(scan_dir, search_terms)
    
    print("\nSummary of findings:")
    for filepath, findings in results.items():
        print(f"File: {filepath}")
        for term, contexts in findings.items():
            print(f"  - {term}: found {len(contexts)} times")
            for ctx in contexts[:5]: # Show first 5
                print(f"    Context: {repr(ctx)}")
