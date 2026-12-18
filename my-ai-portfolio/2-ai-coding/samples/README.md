# 📂 Input Dataset — Student Attendance & OD Samples (`samples/`)

| Project | Parent Script | Dataset Scope | Schema Alignment |
| :--- | :--- | :--- | :--- |
| **Attendance Shortfall Alert System (AI-46)** | [`file_extraction.py`](../file_extraction.py) | 5 Synthetic Student Documents (`sample_1.txt` – `sample_5.txt`) | **100% Matched** (`student_id`, `section`, `subject`) |

---

## 1. 📊 SAMPLES AT A GLANCE

| # | File Name | Document Type | Student ID | Section | Subject | Absence / OD Dates | Extracted Reason |
| :--- | :--- | :--- | :---: | :---: | :--- | :--- | :--- |
| **1** | **[`sample_1.txt`](./sample_1.txt)** | **Medical Certificate** | **`S011`** | `B` | Physics | `10-12-2026 to 12-12-2026` | Viral fever and acute throat infection |
| **2** | **[`sample_2.txt`](./sample_2.txt)** | **On-Duty (OD) Letter** | **`S010`** | `A` | Chemistry | `14 Dec 2026` | Inter-College AI Hackathon at Anna University |
| **3** | **[`sample_3.txt`](./sample_3.txt)** | **Sports OD Slip** | **`S021`** | `C` | Mathematics | `2026-12-15` | University Zone Basketball Tournament |
| **4** | **[`sample_4.txt`](./sample_4.txt)** | **Parent Leave Note** | **`S027`** | `C` | Mathematics | `01/12/2026 to 03/12/2026` | Family medical emergency in hometown |
| **5** | **[`sample_5.txt`](./sample_5.txt)** | **Hospital Discharge** | **`S030`** | `C` | Physics | `16.12.2026` | Outpatient dental surgery follow-up |
| | **Total Dataset** | **5 Distinct Formats** | **5 IDs** | **3 Secs** | **3 Subjects** | **5 Date Styles** | **0 `"Not Found"` Fields** |

---

## 2. 🧪 WHY THESE 5 SAMPLES WERE DESIGNED THIS WAY

| Test Dimension | Variations Covered Across `sample_1.txt` – `sample_5.txt` | Purpose in Testing [`file_extraction.py`](../file_extraction.py) |
| :--- | :--- | :--- |
| **ID Label Aliases** | `Student ID:`, `Roll No:`, `Register No:`, `ID:` | Proves regex handles different college form headers |
| **Section & Subject Keys** | `Section:` vs. `Sec:` · `Subject:` vs. `Course:` | Ensures reliable mapping to Streamlit CSV columns |
| **Date Format Diversity** | `DD-MM-YYYY`, `DD Mon YYYY`, `YYYY-MM-DD`, `DD/MM/YYYY`, `DD.MM.YYYY` | Tests format-agnostic date capture across 5 styles |
| **Reason Field Aliases** | `Diagnosis:`, `Event:`, `Purpose:`, `Reason:`, `Remarks:` | Verifies extraction across medical, sports, and academic notes |

---

## 3. 📄 RAW SAMPLE CONTENTS (BOXED REFERENCE)

### 1️⃣ `sample_1.txt` — Medical Certificate
    MEDICAL CERTIFICATE
    Student ID: S011
    Section: B
    Subject: Physics
    Absence Dates: 10-12-2026 to 12-12-2026
    Diagnosis: Viral fever and acute throat infection (advised 3 days rest)
    Certified By: Dr. R. Krishnan, MBBS, General Physician

### 2️⃣ `sample_2.txt` — On-Duty (OD) Permission Letter
    ON-DUTY (OD) PERMISSION LETTER
    Roll No: S010
    Sec: A
    Course: Chemistry
    Date: 14 Dec 2026
    Event: Inter-College AI Hackathon at Anna University, Chennai
    Approved By: Faculty Coordinator, Department of ECE

### 3️⃣ `sample_3.txt` — Sports Representation OD Slip
    SPORTS REPRESENTATION OD SLIP
    Register No: S021
    Section: C
    Subject: Mathematics
    Period: 2026-12-15
    Purpose: University Zone Basketball Tournament
    Verified By: Director of Physical Education

### 4️⃣ `sample_4.txt` — Parent Leave Note
    PARENT LEAVE NOTE
    ID: S027
    Sec: C
    Subject: Mathematics
    Leave Dates: 01/12/2026 to 03/12/2026
    Reason: Family medical emergency in hometown
    Signed: Parent / Guardian of S027

### 5️⃣ `sample_5.txt` — Hospital Discharge Summary
    HOSPITAL DISCHARGE SUMMARY
    Student ID: S030
    Section: C
    Course: Physics
    Dates: 16.12.2026
    Remarks: Outpatient dental surgery follow-up
    Hospital: Apollo Dental & Specialty Clinic, Chennai

---

## 4. ✅ FINAL SUMMARY & VERIFICATION NOTES

| Category | Key Findings & Audit Details |
| :--- | :--- |
| **Overall Result** | All **5 sample documents (`sample_1.txt` – `sample_5.txt`)** were processed by [`file_extraction.py`](../file_extraction.py) with **100% accuracy (25/25 fields extracted, 0 `"Not Found"` values)** as verified in [`result.md`](../result.md). |
| **Best Design Feature** | Testing across **4 different ID labels** (`Student ID`, `Roll No`, `Register No`, `ID`) and **5 distinct date formats** confirms the parser handles real-world college slip variations without breaking. |
| **Schema Integration** | Every extracted record maps cleanly to `student_id`, `section`, and `subject`, allowing faculty to verify valid medical or On-Duty (OD) leave before sending parent attendance alerts. |
| **Honest Limitations** | All 5 files are clean UTF-8 text documents; real scanned photos or handwritten medical certificates would require an OCR pre-processing step before regex extraction. |
| **Responsible AI & Privacy** | The dataset uses **100% synthetic student IDs (`S010`–`S030`)** and fictional clinic names—zero real student health records or personal contact details are stored in the repository. |
