# JammyDodger 🍪

An educational cybersecurity research lab and CTF utility demonstrating Java object deserialisation vulnerabilities and automated Python payload delivery.

## Overview
Deserialisation flaws occur when untrusted data is used to instantiate objects without adequate validation. This repository contains:
1. **Target Java Service (`VulnerableApp.java`)**: A minimal service demonstrating vulnerable `readObject()` handling.
2. **Python Exploit Utility (`jammy_dodger.py`)**: A reconnaissance and payload-generation script capable of detecting Java magic bytes (`0xAC ED`), crafting hex payloads, and delivering them against target endpoints during CTF challenges.

## Requirements
- Java Development Kit (JDK 11+)
- Python 3.8+
- Python dependencies in `requirements.txt`
