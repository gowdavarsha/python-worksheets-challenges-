import re
import os
import csv
import json
import glob
import argparse
import unittest


def q(n):
    print(f"\n--- Q{n} ---")


LOG_PATTERN = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d+)\s+(INFO|DEBUG|WARNING|WARN|ERROR):?\s*(?:\[(\w+)\])?\s*-\s*(.*)$"
)


# Q1: Task 1: Word Count Script
# Covers: Basic syntax, data types, and file I/O
# Description: Read a text file, count the frequency of each word, and output the results as a dictionary.
# Validation: Verify that the output dictionary correctly represents word counts for given test files.
q(1)
word_count = {}
with open("small_log.txt", "r") as file:
    for line in file:
        for word in line.split():
            word_count[word] = word_count.get(word, 0) + 1
print(word_count)

# Q2: Task 2: Log Filter
# Covers: File I/O and exception handling
# Description: Process a log file to extract lines containing "ERROR" and write them to a new file,
# handling missing files gracefully.
# Validation: Check that the output file contains only the lines that meet the filter criteria.
q(2)
for filename in ["data_log.txt", "missing_file.txt"]:
    try:
        with open(filename, "r") as infile:
            error_lines = [line for line in infile if "ERROR" in line]
        with open("errors_only.txt", "w") as outfile:
            outfile.writelines(error_lines)
        print(f"{filename}: {len(error_lines)} ERROR lines written to errors_only.txt")
    except FileNotFoundError:
        print(f"Error: {filename} not found.")

with open("errors_only.txt", "r") as file:
    print(all("ERROR" in line for line in file))

# Q3: Task 3: Log Parser
# Covers: String manipulation and regular expressions
# Description: Extract and format key details (timestamp, severity, message) from each log entry.
# Validation: Ensure that the parsed elements match the expected values for sample log entries.
q(3)
with open("small_log.txt", "r") as file:
    for line in file:
        match = LOG_PATTERN.match(line.strip())
        if match:
            timestamp, severity, module, message = match.groups()
            print(f"{timestamp} | {severity} | {message}")

# Q4: Task 4: Modular Code Development
# Covers: Functions, modular programming, and data structures
# Description: Refactor the log parser into reusable functions, and group log entries by severity using dictionaries.
# Validation: Test the functions independently to ensure they work correctly with predefined inputs.
q(4)


def parse_line(line):
    match = LOG_PATTERN.match(line.strip())
    if not match:
        return None
    timestamp, severity, module, message = match.groups()
    return {"timestamp": timestamp, "severity": severity, "module": module, "message": message}


def parse_file(filename):
    entries = []
    with open(filename, "r") as file:
        for line in file:
            entry = parse_line(line)
            if entry:
                entries.append(entry)
    return entries


def group_by_severity(entries):
    groups = {}
    for entry in entries:
        groups.setdefault(entry["severity"], []).append(entry)
    return groups


entries = parse_file("data_log.txt")
groups = group_by_severity(entries)
for severity, items in groups.items():
    print(severity, len(items))

# Q5: Task 5: Command-Line Tool
# Covers: Command-line argument parsing and list comprehensions
# Description: Create a script that accepts file names and search terms from the command line,
# processes logs, and outputs filtered results.
# Validation: Run the script with various arguments to ensure that the output changes as expected.
# (Run from terminal: python file_handling_worksheet_module_12.py small_log.txt ERROR)
q(5)


def search_logs(args_list):
    parser = argparse.ArgumentParser(description="Search log files for a term")
    parser.add_argument("files", nargs="+", help="log file names")
    parser.add_argument("term", help="search term")
    args = parser.parse_args(args_list)
    results = []
    for name in args.files:
        with open(name, "r") as file:
            results += [line.strip() for line in file if args.term in line]
    return results


for line in search_logs(["small_log.txt", "moderate_log.txt", "ERROR"]):
    print(line)

# Q6: Task 6: Unit Testing
# Covers: Basic unit testing
# Description: Write tests using a framework like unittest or pytest to validate the functionality
# of the previously developed scripts.
# Validation: Ensure that all tests pass when the functions are correct and that failures are flagged
# when errors are introduced.
q(6)


class TestLogFunctions(unittest.TestCase):
    def test_parse_valid_line(self):
        line = "2025-03-01 08:10:00,003 ERROR: [Service] - Service X failed to start."
        entry = parse_line(line)
        self.assertEqual(entry["severity"], "ERROR")
        self.assertEqual(entry["module"], "Service")
        self.assertEqual(entry["message"], "Service X failed to start.")

    def test_parse_invalid_line(self):
        self.assertIsNone(parse_line("Misformatted log line without proper structure."))

    def test_group_by_severity(self):
        data = [{"severity": "INFO"}, {"severity": "ERROR"}, {"severity": "INFO"}]
        result = group_by_severity(data)
        self.assertEqual(len(result["INFO"]), 2)
        self.assertEqual(len(result["ERROR"]), 1)


unittest.main(argv=["ignored"], exit=False)

# Q7: Task 7: CSV Data Analyzer
# Concepts: File I/O, data structures (lists and dictionaries), list comprehensions, and basic data analysis.
# Description: Develop a script that reads a CSV file containing columns such as "TestCase," "Status," and
# "ExecutionTime." The script should produce a summary report showing counts for each status
# (e.g., Passed, Failed) and compute the average execution time.
# Validation: Use a sample CSV file and compare the output summary with expected statistics.
q(7)
with open("tests.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["TestCase", "Status", "ExecutionTime"])
    writer.writerows([["T1", "Passed", 1.5], ["T2", "Failed", 2.5], ["T3", "Passed", 2.0], ["T4", "Passed", 4.0]])

with open("tests.csv", "r") as file:
    rows = list(csv.DictReader(file))

status_count = {}
for row in rows:
    status_count[row["Status"]] = status_count.get(row["Status"], 0) + 1
times = [float(row["ExecutionTime"]) for row in rows]
print(status_count)
print("Average execution time:", sum(times) / len(times))

# Q8: Task 8: JSON Configuration Updater
# Concepts: File I/O, JSON processing, dictionary manipulation, and exception handling.
# Description: Create a script that loads a JSON configuration file, updates specific keys based on given
# conditions (for example, updating a version number or toggling a feature flag), and writes the modified
# configuration back to disk.
# Validation: Test the script with a sample JSON file and ensure only the intended keys are modified while
# the rest of the configuration remains intact.
q(8)
with open("config.json", "w") as file:
    json.dump({"app": "demo", "version": "1.0", "dark_mode": False, "port": 8080}, file, indent=4)

try:
    with open("config.json", "r") as file:
        config = json.load(file)
    config["version"] = "1.1"
    config["dark_mode"] = not config["dark_mode"]
    with open("config.json", "w") as file:
        json.dump(config, file, indent=4)
    print(config)
except FileNotFoundError:
    print("Config file not found.")
except json.JSONDecodeError:
    print("Config file is not valid JSON.")

# Q9: Task 9: Directory Log Aggregator
# Concepts: File I/O, directory traversal (using modules such as os or glob), string manipulation,
# and aggregation using dictionaries.
# Description: Write a script that scans a specified directory for all .log files, processes each file, and
# aggregates counts of different log levels (e.g., INFO, WARNING, ERROR) into a single summary dictionary.
# Validation: Place several sample log files in a test directory and verify that the aggregated counts
# correctly reflect the combined data from all files.
q(9)
directory = "."
summary = {}
for path in glob.glob(os.path.join(directory, "*.log")):
    with open(path, "r") as file:
        for line in file:
            parts = line.split()
            if len(parts) >= 3:
                level = parts[2].rstrip(":")
                if level in ("INFO", "DEBUG", "WARNING", "ERROR"):
                    summary[level] = summary.get(level, 0) + 1
print(summary)

# Q10: Task 10: Data Format Converter (CSV to JSON)
# Concepts: File I/O, CSV and JSON modules, data transformation, and list comprehensions.
# Description: Develop a script that reads data from a CSV file and converts each row into a JSON object.
# The final output should be a JSON file containing an array of these objects.
# Validation: Provide a sample CSV file and confirm that the output JSON file accurately represents the
# CSV content structure.
q(10)
with open("tests.csv", "r") as file:
    data = [dict(row) for row in csv.DictReader(file)]
with open("tests.json", "w") as file:
    json.dump(data, file, indent=4)
print(data)

# Q11: Task 11: Nested Data Structure Flattener
# Concepts: Handling nested dictionaries/lists, recursion or iterative approaches, and data transformation
# using comprehensions.
# Description: Create a script that accepts a nested dictionary (for example, loaded from a JSON file) and
# flattens it into a single-level dictionary. Use a separator (like an underscore) to concatenate nested keys
# into new single keys.
# Validation: Use a sample nested structure to verify that the output dictionary correctly maps all nested
# values to single-level keys.
q(11)


def flatten(d, parent_key="", sep="_"):
    flat = {}
    for key, value in d.items():
        new_key = parent_key + sep + key if parent_key else key
        if isinstance(value, dict):
            flat.update(flatten(value, new_key, sep))
        else:
            flat[new_key] = value
    return flat


nested = {"a": 1, "b": {"c": 2, "d": {"e": 3}}, "f": {"g": 4}}
print(flatten(nested))

# Q12: Task 12: Custom Log Filter with Criteria
# Concepts: Advanced string manipulation, regular expressions, file I/O, and dictionary usage.
# Description: Write a script that reads a log file and filters entries based on custom criteria - such as
# logs within a specific time range or containing a particular keyword pattern. Employ regex to accurately
# extract and process these elements.
# Validation: Run the script on sample log data and confirm that the filtered output matches the specified
# criteria.
q(12)


def filter_logs(filename, start, end, keyword):
    result = []
    with open(filename, "r") as file:
        for line in file:
            match = re.match(r"^\d{4}-\d{2}-\d{2} (\d{2}:\d{2}:\d{2}),\d+", line)
            if match and start <= match.group(1) <= end and re.search(keyword, line):
                result.append(line.strip())
    return result


filtered = filter_logs("data_log.txt", "08:00:00", "08:01:00", r"ERROR|WARNING")
print(len(filtered))
for line in filtered[:5]:
    print(line)
