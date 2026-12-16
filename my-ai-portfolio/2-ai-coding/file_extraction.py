"""
===============================================================================
  ATTENDANCE DOCUMENT EXTRACTOR — Attendance Shortfall Alert System
  Extracts structured fields (student_id, section, subject, dates, reason)
  from student medical certificates, On-Duty (OD) slips, and leave notes
  to match the Streamlit CSV schema (student_id, section, subject).
===============================================================================
"""

import glob
import json
import os
import re


# -----------------------------------------------------------------------------
# 1. EXTRACT STRUCTURED ATTENDANCE FIELDS FROM DOCUMENT TEXT
# -----------------------------------------------------------------------------
def extract_attendance_document(text: str, filename: str) -> dict:
    # Extract Document Type from the first non-empty line
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    document_type = lines[0] if lines else "Attendance Note"

    # Extract Student ID (e.g., S011, S010, S021, S027, S030)
    id_match = re.search(
        r"(?:Student ID|ID|Roll No|Register No):\s*(S\d+)", text, re.IGNORECASE
    )
    student_id = id_match.group(1).upper() if id_match else "Not Found"

    # Extract Section (A, B, C)
    sec_match = re.search(
        r"(?:Section|Sec):\s*([A-Z])", text, re.IGNORECASE
    )
    section = sec_match.group(1).upper() if sec_match else "Not Found"

    # Extract Subject (Physics, Chemistry, Mathematics)
    sub_match = re.search(
        r"(?:Subject|Course):\s*(.+)", text, re.IGNORECASE
    )
    subject = sub_match.group(1).strip() if sub_match else "Not Found"

    # Extract Absence / On-Duty Dates
    date_match = re.search(
        r"(?:Absence Dates|Leave Dates|Dates|Date|Period):\s*(.+)", text, re.IGNORECASE
    )
    dates = date_match.group(1).strip() if date_match else "Not Found"

    # Extract Reason / Purpose
    reason_match = re.search(
        r"(?:Reason|Diagnosis|Event|Purpose|Remarks):\s*(.+)", text, re.IGNORECASE
    )
    reason = reason_match.group(1).strip() if reason_match else "Not Found"

    return {
        "project": "Attendance Shortfall Alert System",
        "file": filename,
        "document_type": document_type,
        "student_id": student_id,
        "section": section,
        "subject": subject,
        "dates": dates,
        "reason": reason,
    }


# -----------------------------------------------------------------------------
# 2. BATCH PROCESS ALL 5 SAMPLE DOCUMENTS & OUTPUT CLEAN JSON
# -----------------------------------------------------------------------------
def main():
    sample_files = sorted(glob.glob("samples/sample_*.txt"))
    extracted_records = []

    for filepath in sample_files:
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        record = extract_attendance_document(content, os.path.basename(filepath))
        extracted_records.append(record)

    print(json.dumps(extracted_records, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
