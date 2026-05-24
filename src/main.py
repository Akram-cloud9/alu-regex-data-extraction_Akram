import re
import json
from pathlib import Path

# -----------------------------
# Read input file safely
# -----------------------------
input_path = Path("../input/raw-text.txt")

with open(input_path, "r", encoding="utf-8") as file:
    text = file.read()

# -----------------------------
# REGEX PATTERNS
# -----------------------------

# General email regex
email_pattern = r'\b[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}\b'

# ALU email validations
alu_email_pattern = r'\b[a-zA-Z0-9._%+-]+@alueducation\.com\b'
alumni_email_pattern = r'\b[a-zA-Z0-9._%+-]+@alumni\.alueducation\.com\b'
si_email_pattern = r'\b[a-zA-Z0-9._%+-]+@si\.alueducation\.com\b'

# Credit card numbers
credit_card_pattern = r'\b(?:\d{4}[- ]?){3}\d{4}\b'

# URLs
url_pattern = r'https?://[^\s]+'

# Phone numbers
phone_pattern = r'(?:\+\d{1,3}\s?)?(?:\(\d{2,4}\)\s?|\d{2,4}[-\s]?)\d{3}[-\s]?\d{3,4}'

# -----------------------------
# EXTRACTION
# -----------------------------

emails = re.findall(email_pattern, text)
alu_emails = re.findall(alu_email_pattern, text)
alumni_emails = re.findall(alumni_email_pattern, text)
si_emails = re.findall(si_email_pattern, text)

credit_cards = re.findall(credit_card_pattern, text)
urls = re.findall(url_pattern, text)
phones = re.findall(phone_pattern, text)

# -----------------------------
# SECURITY FILTERS
# -----------------------------

# Remove dangerous javascript URLs
safe_urls = [
    url for url in urls
    if not url.lower().startswith("javascript:")
]

# Mask credit cards
masked_cards = []

for card in credit_cards:
    digits = re.sub(r'[- ]', '', card)

    if len(digits) == 16:
        masked = "**** **** **** " + digits[-4:]
        masked_cards.append(masked)

# Remove suspicious emails
safe_emails = []

for email in emails:
    if ".." not in email and "@@" not in email:
        safe_emails.append(email)

# -----------------------------
# OUTPUT
# -----------------------------

results = {
    "emails": safe_emails,
    "alu_official_emails": alu_emails,
    "alu_alumni_emails": alumni_emails,
    "alu_si_emails": si_emails,
    "credit_cards": masked_cards,
    "urls": safe_urls,
    "phone_numbers": phones
}

# Save JSON output
output_path = Path("../output/sample-output.json")

with open(output_path, "w", encoding="utf-8") as outfile:
    json.dump(results, outfile, indent=4)

# Console summary
print(json.dumps(results, indent=4))
	
