import re
import json
import argparse


def q(n):
    print(f"\n--- Q{n} ---")


LOG_FILE = "data_log.txt"
LOG_PATTERN = re.compile(
    r"^(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2},\d+)\s+(INFO|DEBUG|WARNING|WARN|ERROR):?\s*(?:\[(\w+)\])?\s*-\s*(.*)$"
)


# Q1: Log Level Counter
# Write a script that reads the provided log file and counts the number of occurrences of each log level
# (INFO, DEBUG, WARNING, ERROR) using file I/O and dictionaries. Avoid using regular expressions for this task.
# Challenge: Ensure your code gracefully handles lines that do not follow the expected format.
q(1)
counts = {"INFO": 0, "DEBUG": 0, "WARNING": 0, "ERROR": 0}
skipped = 0
with open(LOG_FILE, "r") as file:
    for line in file:
        parts = line.split()
        if len(parts) >= 3 and parts[2].rstrip(":") in counts:
            counts[parts[2].rstrip(":")] += 1
        else:
            skipped += 1
print(counts)
print("Skipped lines:", skipped)

# Q2: Error Log Extractor
# Using basic string manipulation (without regex), write a script that filters and prints all log entries
# containing the word "ERROR".
# Challenge: Verify that only well-formed error lines are extracted while ignoring misformatted lines.
q(2)
with open(LOG_FILE, "r") as file:
    for line in file:
        parts = line.split()
        if len(parts) >= 3 and len(parts[0]) == 10 and parts[2].rstrip(":") == "ERROR":
            print(line.strip())

# Q3: Log Parser to Dictionary
# Develop a function that reads each line of the log file and parses it into a dictionary with keys:
# timestamp, log_level, module (if available), and message. Return a list of such dictionaries.
# Challenge: Handle lines that deviate from the standard format by either skipping them or recording
# an error message.
q(3)


def parse_log_file(filename):
    entries = []
    errors = []
    with open(filename, "r") as file:
        for number, line in enumerate(file, 1):
            if not line.strip():
                continue
            match = LOG_PATTERN.match(line.strip())
            if match:
                timestamp, level, module, message = match.groups()
                entries.append({"timestamp": timestamp, "log_level": level, "module": module, "message": message})
            else:
                errors.append(f"Line {number}: invalid format")
    return entries, errors


entries, errors = parse_log_file(LOG_FILE)
print(len(entries), "valid entries")
print(len(errors), "invalid lines")
print(entries[0])

# Q4: Group Logs by Module
# Using the output from Question 3, write a function that groups log entries by their module.
# For each module, output the count of log entries.
# Challenge: Use dictionary comprehensions or iterative methods to build the grouped result.
q(4)


def group_by_module(entries):
    modules = {entry["module"] for entry in entries}
    return {m: len([e for e in entries if e["module"] == m]) for m in modules}


print(group_by_module(entries))

# Q5: Format Validator with Exception Handling
# Create a script that reads the log file and identifies lines that do not match the expected log format.
# For each misformatted line, log a warning with its line number while continuing to process the rest
# of the file.
# Challenge: Ensure that your solution uses try-except blocks to catch and handle exceptions without crashing.
q(5)
try:
    with open(LOG_FILE, "r") as file:
        for number, line in enumerate(file, 1):
            try:
                if not LOG_PATTERN.match(line.strip()):
                    raise ValueError("misformatted line")
            except ValueError:
                print(f"WARNING: Line {number} is misformatted: {line.strip()}")
except FileNotFoundError:
    print("Log file not found.")

# Q6: JSON Log Converter
# Write a script that converts the log file into a JSON file. Each log entry should be a JSON object
# containing the keys: timestamp, log_level, module, and message.
# Challenge: Ensure that the JSON output correctly represents all valid log entries while ignoring or
# flagging misformatted lines.
q(6)
entries, errors = parse_log_file(LOG_FILE)
with open("logs.json", "w") as file:
    json.dump(entries, file, indent=4)
print(len(entries), "entries written to logs.json")
print(len(errors), "misformatted lines flagged")

# Q7: Command-Line Log Filter
# Develop a command-line tool using Python's argparse module that accepts two arguments: a log level
# (e.g., "ERROR") and a module name. The script should filter the log file to print only those entries
# matching both criteria.
# Challenge: Validate the command-line inputs and provide helpful error messages for invalid or missing
# arguments.
# (Run from terminal: python file_handling_challenges_module_12.py ERROR Database)
q(7)


def filter_cli(args_list):
    parser = argparse.ArgumentParser(description="Filter logs by level and module")
    parser.add_argument("level", choices=["INFO", "DEBUG", "WARNING", "ERROR"], help="log level")
    parser.add_argument("module", help="module name")
    args = parser.parse_args(args_list)
    entries, errors = parse_log_file(LOG_FILE)
    return [e for e in entries if e["log_level"] == args.level and e["module"] == args.module]


for entry in filter_cli(["ERROR", "Database"])[:5]:
    print(entry)

try:
    filter_cli(["FATAL", "Database"])
except SystemExit:
    print("Invalid arguments handled.")

# Q8: Regular Expression Challenge (IP Address Extractor)
# Write a Python function that uses a regular expression to extract all unique IPv4 addresses from the
# log file. Some log messages include IP addresses (e.g., "Ping to server 192.168.1.100 succeeded").
# Return a list of unique IP addresses found.
# Challenge: Ensure your regex correctly matches typical IPv4 formats and does not capture invalid patterns.
q(8)
IP_PATTERN = r"\b(?:(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\.){3}(?:25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)\b"


def extract_ips(filename):
    ips = []
    with open(filename, "r") as file:
        for line in file:
            for ip in re.findall(IP_PATTERN, line):
                if ip not in ips:
                    ips.append(ip)
    return ips


ips = extract_ips(LOG_FILE)
print(len(ips), "unique IPs")
print(ips[:5])
print(re.findall(IP_PATTERN, "bad 999.1.1.1 and 300.2.2.2 but good 10.0.0.1"))