# JSON and YAML Optimization Tool for Software Navigation APIs

A Python-based command-line application for validating, converting, optimizing, searching, and comparing JSON and YAML files. This tool is useful for developers working with configuration files, REST APIs, microservices, and software navigation systems.

---

## Features

* Validate JSON files
* Validate YAML files
* Convert JSON to YAML
* Convert YAML to JSON
* Optimize JSON files

  * Remove `null` values
  * Sort keys alphabetically
* Pretty-print JSON
* Minify JSON
* Search JSON using JSONPath expressions
* Compare two JSON files and display differences

---

## Technologies Used

* Python 3.x
* PyYAML
* jsonpath-ng
* DeepDiff

---

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/json-yaml-optimization-tool.git
cd json-yaml-optimization-tool
```

### Install dependencies

```bash
pip install pyyaml jsonpath-ng deepdiff
```

---

## Project Structure

```text
json_yaml_optimizer.py
README.md
```

---

## Running the Application

Execute the following command:

```bash
python json_yaml_optimizer.py
```

---

## Menu Options

```text
1. Validate JSON
2. Validate YAML
3. JSON → YAML
4. YAML → JSON
5. Optimize JSON
6. Pretty Print JSON
7. Minify JSON
8. Search JSON (JSONPath)
9. Compare Two JSON Files
10. Exit
```

---

## Example

### Sample JSON

```json
{
    "name": "John",
    "age": 30,
    "city": null,
    "skills": [
        "Python",
        "YAML"
    ]
}
```

### Optimized Output

```json
{
    "age": 30,
    "name": "John",
    "skills": [
        "Python",
        "YAML"
    ]
}
```

---

## JSONPath Search Example

Expression:

```text
$.skills[*]
```

Output:

```text
Python
YAML
```

---

## Requirements

* Python 3.8 or later
* PyYAML
* jsonpath-ng
* DeepDiff

Install all dependencies with:

```bash
pip install pyyaml jsonpath-ng deepdiff
```

---

## Applications

* API configuration management
* Software navigation APIs
* REST API development
* Configuration file validation
* Data transformation
* JSON/YAML debugging
* DevOps automation
* Microservices development

---

## Future Enhancements

* Graphical User Interface (Tkinter or PyQt)
* Drag-and-drop file support
* JSON Schema validation
* YAML Schema validation
* XML support
* CSV conversion
* Batch processing
* REST API using Flask or FastAPI
* Syntax highlighting
* Export comparison reports
* Logging and audit reports

---

## License

This project is released under the MIT License.

---

## Author

Developed as a Python utility for efficient JSON and YAML processing, optimization, and software navigation workflows.
