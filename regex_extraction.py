import re

sample_text = """
user@example.com
firstname.lastname@company.co.uk
https://www.example.com
(123) 456-7890
123-456-7890
1234 5678 9012 3456
14:30
2:30 PM
<p>Hello World</p>
#example
$19.99
"""

patterns = {
    "Emails": r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}",
    "URLs": r"https?://[^\s]+",
    "Phone Numbers": r"(?:\(\d{3}\)\s?\d{3}[-.]\d{4}|\d{3}[-.]\d{3}[-.]\d{4})",
    "Credit Cards": r"\d{4}(?:[ -]?\d{4}){3}",   # matches xxxx xxxx xxxx xxxx
    "Time": r"(?:[0-1]?[0-9]:[0-5][0-9]\s?(?:AM|PM)|[0-2]?[0-9]:[0-5][0-9])",
    "HTML Tags": r"<[^>]+>",
    "Hashtags": r"#\w+",
    "Currency": r"\$\d+(?:,\d{3})*(?:\.\d{2})?", # matches $19.99
}

for name, pattern in patterns.items():
    matches = re.findall(pattern, sample_text)
    print(f"{name}: {matches}")
