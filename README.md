# Threat Intelligence IOC Parser

A beginner-friendly Python cybersecurity project that reads threat intelligence data from a mock dataset, identifies Indicators of Compromise (IOCs), extracts IP addresses and domains, and stores the results in structured JSON format.

## Project Objective

The purpose of this project is to practice basic Threat Intelligence automation using Python.

The script performs the following tasks:

1. Reads threat data from a text file.
2. Identifies IPv4 addresses using Regular Expressions (Regex).
3. Identifies domain names using Regex.
4. Collects the extracted indicators.
5. Removes duplicate indicators.
6. Stores the results in structured JSON format.
7. Displays the extracted threat intelligence in the terminal.

## Project Structure

```text
Threat-Intelligence-Project/
│
├── threat_parser.py
├── threat_data.txt
├── structured_threat_data.json
└── README.md
```

## Technologies Used

- Python 3
- Regular Expressions (`re`)
- JSON (`json`)
- File Handling
- Git
- GitHub

## Python Concepts Practiced

- Variables
- Lists
- `for` loops
- `if` statements
- File handling
- `open()`
- `readlines()`
- `write()`
- Regular Expressions
- `re.findall()`
- List `.append()`
- `set()` for removing duplicates
- JSON
- `json.dump()`

## Threat Intelligence Concepts

### What is an IOC?

An **Indicator of Compromise (IOC)** is a piece of information that may indicate malicious or suspicious activity.

Examples include:

- IP addresses
- Domain names
- File hashes
- URLs
- Email addresses

In this project, the main IOC types extracted are:

- IPv4 addresses
- Domain names

## Input

The project uses a mock dataset named:

```text
threat_data.txt
```

Example:

```text
2026-08-08 ALERT Connection detected from 185.220.101.1
2026-08-08 ALERT Malicious domain evil-example.com detected
2026-08-08 ALERT Suspicious connection from 45.33.32.156
```

The dataset contains 20 sample threat records.

> Note: The IP addresses and domains in this project are used as mock learning data and should not be treated as confirmed malicious indicators.

## How the Script Works

### 1. Read the threat data

```python
with open("threat_data.txt", "r") as file:
    lines = file.readlines()
```

### 2. Define Regex patterns

The script uses Regular Expressions to identify IPv4 addresses and domains.

```python
ip_pattern = r"\b(?:\d{1,3}\.){3}\d{1,3}\b"
```

A separate Regex pattern is used for domains.

### 3. Extract IP addresses

```python
ips = re.findall(ip_pattern, line)
```

The script searches each line and extracts matching IP addresses.

### 4. Extract domains

The script similarly searches each line for domain names.

### 5. Remove duplicates

Duplicate values are removed using:

```python
list(set(ip_addresses))
```

### 6. Create structured IOC data

The extracted information is organized into a Python dictionary:

```python
threat_data = {
    "ip_addresses": ip_addresses,
    "domains": domains,
    "iocs": iocs
}
```

### 7. Save the results as JSON

The structured data is saved to:

```text
structured_threat_data.json
```

using:

```python
json.dump(threat_data, file, indent=4)
```

## Example Output

The generated JSON file has a structure similar to:

```json
{
    "ip_addresses": [
        "185.220.101.1",
        "45.33.32.156"
    ],
    "domains": [
        "evil-example.com",
        "bad-domain.net"
    ],
    "iocs": [
        "185.220.101.1",
        "45.33.32.156",
        "evil-example.com",
        "bad-domain.net"
    ]
}
```

## How to Run

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Open the project

Open the project folder in VS Code.

### Step 3: Run the Python script

Open the VS Code terminal and run:

```bash
python threat_parser.py
```

The script will extract the IP addresses and domains and create:

```text
structured_threat_data.json
```

## Expected Terminal Output

```text
Threat Intelligence Extraction Complete!
----------------------------------------

IP Addresses Found:
185.220.101.1
45.33.32.156
103.21.244.10
...

Domains Found:
evil-example.com
bad-domain.net
...

Total IPs: 10
Total Domains: 10
Total IOCs: 20

Data saved to structured_threat_data.json
```

## GitHub Workflow

The project can be pushed to GitHub using:

```bash
git init
git add .
git commit -m "Add threat intelligence IOC parser"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

## Future Improvements

This project can be expanded by:

- Connecting to a real Threat Intelligence API
- Extracting file hashes such as MD5, SHA1, and SHA256
- Extracting URLs
- Extracting email addresses
- Validating IPv4 addresses
- Classifying IOC types
- Adding IOC confidence scores
- Using real CTI feeds
- Integrating a threat intelligence service
- Building a simple dashboard
- Adding automated threat enrichment

## Learning Outcome

This project provided practical experience with:

**Python + File Handling + Regex + JSON + IOC Extraction + Basic Threat Intelligence Automation + Git/GitHub**

It demonstrates how Python can be used to process raw security data and convert it into structured threat intelligence that can be used for further analysis.
