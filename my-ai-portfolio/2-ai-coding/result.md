# 📊 Extraction Results — Attendance Shortfall Alert System

**Source Script:** [`file_extraction.py`](./file_extraction.py)  
**Input Dataset:** 5 Student Medical, On-Duty (OD) & Leave Documents (`samples/sample_1.txt` – `sample_5.txt`)  
**Records Processed:** `5 / 5` (`100%` matched to Streamlit CSV schema: `student_id`, `section`, `subject`)

---

## **1. 📋 SUMMARY TABLE OF EXTRACTED RECORDS**

| File | Document Type | Student ID | Section | Subject | Absence / OD Dates | Extracted Reason |
| :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| `sample_1.txt` | Medical Certificate | **`S011`** | `B` | Physics | `10-12-2026 to 12-12-2026` | Viral fever and acute throat infection |
| `sample_2.txt` | On-Duty (OD) Letter | **`S010`** | `A` | Chemistry | `14 Dec 2026` | Inter-College AI Hackathon at Anna University |
| `sample_3.txt` | Sports OD Slip | **`S021`** | `C` | Mathematics | `2026-12-15` | University Zone Basketball Tournament |
| `sample_4.txt` | Parent Leave Note | **`S027`** | `C` | Mathematics | `01/12/2026 to 03/12/2026` | Family medical emergency in hometown |
| `sample_5.txt` | Hospital Discharge | **`S030`** | `C` | Physics | `16.12.2026` | Outpatient dental surgery follow-up |

---

## **2. 💻 GENERATED JSON OUTPUT**

```json
[
  {
    "project": "Attendance Shortfall Alert System",
    "file": "sample_1.txt",
    "document_type": "MEDICAL CERTIFICATE",
    "student_id": "S011",
    "section": "B",
    "subject": "Physics",
    "dates": "10-12-2026 to 12-12-2026",
    "reason": "Viral fever and acute throat infection (advised 3 days rest)"
  },
  {
    "project": "Attendance Shortfall Alert System",
    "file": "sample_2.txt",
    "document_type": "ON-DUTY (OD) PERMISSION LETTER",
    "student_id": "S010",
    "section": "A",
    "subject": "Chemistry",
    "dates": "14 Dec 2026",
    "reason": "Inter-College AI Hackathon at Anna University, Chennai"
  },
  {
    "project": "Attendance Shortfall Alert System",
    "file": "sample_3.txt",
    "document_type": "SPORTS REPRESENTATION OD SLIP",
    "student_id": "S021",
    "section": "C",
    "subject": "Mathematics",
    "dates": "2026-12-15",
    "reason": "University Zone Basketball Tournament"
  },
  {
    "project": "Attendance Shortfall Alert System",
    "file": "sample_4.txt",
    "document_type": "PARENT LEAVE NOTE",
    "student_id": "S027",
    "section": "C",
    "subject": "Mathematics",
    "dates": "01/12/2026 to 03/12/2026",
    "reason": "Family medical emergency in hometown"
  },
  {
    "project": "Attendance Shortfall Alert System",
    "file": "sample_5.txt",
    "document_type": "HOSPITAL DISCHARGE SUMMARY",
    "student_id": "S030",
    "section": "C",
    "subject": "Physics",
    "dates": "16.12.2026",
    "reason": "Outpatient dental surgery follow-up"
  }
]
```

---

## **3. ✅ VERIFICATION NOTES**
* All **5 student records** (`S011`, `S010`, `S021`, `S027`, `S030`) extracted with zero `"Not Found"` fields.
* Output keys map directly to the **Attendance Shortfall Alert System** CSV schema so faculty can verify valid medical/OD absences before sending parent shortfall alerts.
