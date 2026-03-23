import os
import re
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def scan_file(filepath, search_terms):
    results = {}
    try:
        with open(filepath, 'rb') as f:
            content = f.read()
            for term in search_terms:
                matches = re.finditer(term.encode('ascii', errors='ignore'), content, re.IGNORECASE)
                for match in matches:
                    start = max(0, match.start() - 30)
                    end = min(len(content), match.end() + 30)
                    context = content[start:end]
                    # Try to decode, or show hex if not possible
                    try:
                        ctx_str = context.decode('ascii', errors='replace').replace('\n', ' ').replace('\r', ' ')
                    except:
                        ctx_str = str(context)
                    
                    if term not in results:
                        results[term] = []
                    results[term].append((match.start(), ctx_str))
    except Exception as e:
        print(f"Error reading {filepath}: {e}")
    return results

if __name__ == "__main__":
    search_terms = ["Adobe", "Photoshop", "adobe.com", "activate", "license", "register", "serial", "http://", "https://"]
    target = "Adobe_Photoshop_7.exe"
    
    findings = scan_file(target, search_terms)
    
    with open("findings_full.txt", "w", encoding="utf-8") as out:
        out.write(f"Findings for {target}:\n")
        for term, occurrences in findings.items():
            out.write(f"\nTerm: {term} (Found {len(occurrences)} times)\n")
            for offset, ctx in occurrences[:20]: # Show first 20 for each
                out.write(f"  Offset: {offset} | Context: {repr(ctx)}\n")
            if len(occurrences) > 20:
                out.write(f"  ... and {len(occurrences) - 20} more\n")
