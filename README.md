# JammyDodger 🍪

An educational cybersecurity research lab and CTF utility demonstrating Java object deserialisation vulnerabilities, with a small Python stream checker.

## Overview
Deserialisation flaws occur when untrusted data is used to instantiate objects without adequate validation. This repository contains:
1. **Target Java Service (`VulnerableApp.java`)**: A minimal service demonstrating vulnerable `readObject()` handling.
2. **Python Stream Checker (`jammy_dodger.py`)**: Checks a file for the Java serialisation header (`AC ED 00 05`) and reports its size. For fuller analysis, use [crumble](https://github.com/b1scu1td3stroy3r/crumble).

## Requirements
- Java Development Kit (JDK 11+)
- Python 3.8+
- Python dependencies in `requirements.txt`

## Usage

```bash
pip install -r requirements.txt
python jammy_dodger.py -f payload.ser

# the vulnerable service, for use in a lab only
javac VulnerableApp.java && java VulnerableApp payload.ser
```
