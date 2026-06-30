"""
JSON & YAML Optimization Tool
-----------------------------
Features:
1. Validate JSON/YAML
2. Convert JSON <-> YAML
3. Pretty Print
4. Minify JSON
5. Remove Null Values
6. Sort Keys
7. Search using JSONPath
8. Compare Two Files

Requirements:
pip install pyyaml jsonpath-ng deepdiff
"""

import json
import yaml
from jsonpath_ng.ext import parse
from deepdiff import DeepDiff


# ----------------------------
# Validation
# ----------------------------
def validate_json(filename):
    try:
        with open(filename, "r") as f:
            json.load(f)
        print("✅ Valid JSON")
    except Exception as e:
        print("❌ Invalid JSON:", e)


def validate_yaml(filename):
    try:
        with open(filename, "r") as f:
            yaml.safe_load(f)
        print("✅ Valid YAML")
    except Exception as e:
        print("❌ Invalid YAML:", e)


# ----------------------------
# Conversion
# ----------------------------
def json_to_yaml(infile, outfile):
    with open(infile, "r") as f:
        data = json.load(f)

    with open(outfile, "w") as f:
        yaml.dump(data, f, sort_keys=False)

    print("✅ Converted JSON → YAML")


def yaml_to_json(infile, outfile):
    with open(infile, "r") as f:
        data = yaml.safe_load(f)

    with open(outfile, "w") as f:
        json.dump(data, f, indent=4)

    print("✅ Converted YAML → JSON")


# ----------------------------
# Remove Null Values
# ----------------------------
def remove_nulls(obj):
    if isinstance(obj, dict):
        return {
            k: remove_nulls(v)
            for k, v in obj.items()
            if v is not None
        }

    if isinstance(obj, list):
        return [remove_nulls(v) for v in obj if v is not None]

    return obj


# ----------------------------
# Optimize JSON
# ----------------------------
def optimize_json(infile, outfile):

    with open(infile, "r") as f:
        data = json.load(f)

    data = remove_nulls(data)

    with open(outfile, "w") as f:
        json.dump(data, f, indent=4, sort_keys=True)

    print("✅ JSON Optimized")


# ----------------------------
# Pretty Print
# ----------------------------
def pretty_print(filename):

    with open(filename) as f:
        data = json.load(f)

    print(json.dumps(data, indent=4))


# ----------------------------
# Minify
# ----------------------------
def minify_json(infile, outfile):

    with open(infile) as f:
        data = json.load(f)

    with open(outfile, "w") as f:
        json.dump(data, f, separators=(",", ":"))

    print("✅ JSON Minified")


# ----------------------------
# JSONPath Search
# ----------------------------
def search_json(filename, expression):

    with open(filename) as f:
        data = json.load(f)

    expr = parse(expression)

    matches = [match.value for match in expr.find(data)]

    print("\nResults:")
    if matches:
        for m in matches:
            print(m)
    else:
        print("No Match Found")


# ----------------------------
# Compare Files
# ----------------------------
def compare_json(file1, file2):

    with open(file1) as f:
        a = json.load(f)

    with open(file2) as f:
        b = json.load(f)

    diff = DeepDiff(a, b)

    print("\nDifference:")
    print(diff)


# ----------------------------
# Menu
# ----------------------------
def menu():

    while True:

        print("\n")
        print("=" * 45)
        print(" JSON & YAML OPTIMIZATION TOOL ")
        print("=" * 45)

        print("1. Validate JSON")
        print("2. Validate YAML")
        print("3. JSON → YAML")
        print("4. YAML → JSON")
        print("5. Optimize JSON")
        print("6. Pretty Print JSON")
        print("7. Minify JSON")
        print("8. Search JSON (JSONPath)")
        print("9. Compare Two JSON Files")
        print("10. Exit")

        choice = input("\nEnter Choice: ")

        if choice == "1":
            validate_json(input("JSON File: "))

        elif choice == "2":
            validate_yaml(input("YAML File: "))

        elif choice == "3":
            json_to_yaml(
                input("Input JSON: "),
                input("Output YAML: ")
            )

        elif choice == "4":
            yaml_to_json(
                input("Input YAML: "),
                input("Output JSON: ")
            )

        elif choice == "5":
            optimize_json(
                input("Input JSON: "),
                input("Output JSON: ")
            )

        elif choice == "6":
            pretty_print(input("JSON File: "))

        elif choice == "7":
            minify_json(
                input("Input JSON: "),
                input("Output JSON: ")
            )

        elif choice == "8":
            search_json(
                input("JSON File: "),
                input("JSONPath Expression: ")
            )

        elif choice == "9":
            compare_json(
                input("First JSON File: "),
                input("Second JSON File: ")
            )

        elif choice == "10":
            print("Goodbye!")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    menu()
