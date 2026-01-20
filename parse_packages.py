#!/usr/bin/env python3
import gzip, json, sys

def parse_packages(file_path):
    data = {}
    with gzip.open(file_path, 'rt', encoding='utf-8') as f:
        pkg = {}
        for line in f:
            line = line.strip()
            if not line:
                if 'Package' in pkg:
                    name = pkg['Package']
                    data[name] = pkg
                pkg = {}
            else:
                if ':' in line:
                    k, v = line.split(':', 1)
                    pkg[k.strip()] = v.strip()
        # Catch last package
        if 'Package' in pkg:
            name = pkg['Package']
            data[name] = pkg
    json_file = file_path.replace('.gz', '.json')
    with open(json_file, 'w') as out:
        json.dump(data, out, indent=2)
    print(f"Saved JSON to {json_file}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: parse_packages.py Packages.gz")
        sys.exit(1)
    parse_packages(sys.argv[1])
