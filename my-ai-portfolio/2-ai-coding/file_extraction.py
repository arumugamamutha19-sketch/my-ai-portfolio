import glob
import json
import os
import re

def extract_invoice_data(text, filename):
    vendor_match = re.search(r"(?:Vendor|From|Company|Supplier|Store):\s*(.+)", text, re.IGNORECASE)
    vendor = vendor_match.group(1).strip() if vendor_match else "Not Found"

    inv_match = re.search(r"(?:Invoice No|Bill Number|Ref No|Invoice #|Memo No):\s*(.+)", text, re.IGNORECASE)
    invoice_no = inv_match.group(1).strip() if inv_match else "Not Found"

    date_match = re.search(r"(?:Invoice Date|Date|Dated|Billing Date):\s*(.+)", text, re.IGNORECASE)
    date = date_match.group(1).strip() if date_match else "Not Found"

    total_match = re.search(r"(?:Total Amount|Grand Total|Net Payable|Total Due|Total):\s*(.+)", text, re.IGNORECASE)
    total = total_match.group(1).strip() if total_match else "Not Found"

    return {
        "file": filename,
        "vendor": vendor,
        "invoice_number": invoice_no,
        "date": date,
        "total_amount": total
    }

def main():
    sample_files = sorted(glob.glob("samples/invoice_*.txt"))
    results = []

    for filepath in sample_files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        data = extract_invoice_data(content, os.path.basename(filepath))
        results.append(data)

    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
