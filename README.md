# ALU Regex Data Extraction Assignment

## Overview

This project extracts and validates structured data from messy real-world text using Regular Expressions (Regex).

The system extracts:

- Email addresses
- ALU-specific email addresses
- Credit card numbers
- URLs
- Phone numbers

The project also demonstrates secure handling of unsafe input.

---

## Features

### Email Validation

Supports:

- General email extraction
- ALU official emails:
  - @alueducation.com
- ALU alumni emails:
  - @alumni.alueducation.com
- ALU SI emails:
  - @si.alueducation.com

### Credit Card Protection

Credit card numbers are masked before output.

### URL Security

Suspicious JavaScript URLs are ignored.

### Defensive Validation

Malformed emails and suspicious input are filtered out.

---

## How to Run

```bash
cd src
python3 main.py
