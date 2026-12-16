# AI Coding Logs — Project Expense File Extraction (`file_extraction.py`)

## 1. Objective
Generate a Python file-extraction script (`file_extraction.py`) using AI to parse structured fields (`Vendor`, `Invoice Number`, `Date`, `Total Amount`) from **5 sample invoices** related to deploying and operating the **Attendance Shortfall Alert System** (Streamlit, Pandas, and Groq API), and compare extraction consistency across **Gemini** and **ChatGPT**.

---

## 2. Prompt Used to Generate `file_extraction.py`
> **ROLE:** You are a Python developer building data-extraction utilities for a college software project.  
> **TASK:** Write a Python script named `file_extraction.py` that reads 5 plain-text invoice files from a `samples/` folder and extracts `vendor`, `invoice_number`, `date`, and `total_amount`.  
> **CONTEXT:** The invoices represent operational expenses for the **Attendance Shortfall Alert System** (Groq API token credits, Streamlit cloud hosting, student shortfall notice printing, RFID/barcode lab hardware, and attendance register stationery) with varied field labels (`Invoice No`, `Bill Number`, `Ref No`, `Invoice #`, `Memo No`) and currency formats (`Rs.`, `INR`, `₹`).  
> **INSTRUCTIONS / CONSTRAINTS:** Use standard Python libraries (`glob`, `json`, `os`, `re`) with no external paid API dependencies so it runs locally offline.  
> **FORMAT:** Output clean, formatted JSON to the console tagged with the project name.

---

## 3. Sample Invoice Data (5 Attendance Shortfall Alert System Samples)

| Sample | File | Vendor | Invoice No. | Date | Total Amount | Expense Purpose |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Sample 1 | `samples/invoice_1.txt` | Groq Cloud AI Services | `GRQ-2026-101` | 12-12-2026 | Rs. 1,500 | Groq API Token Credits for Alert Drafts |
| Sample 2 | `samples/invoice_2.txt` | Apex Cloud Hosting India, Bengaluru | `APX/26/442` | 14 Dec 2026 | INR 2,124 | Streamlit App Cloud Deployment |
| Sample 3 | `samples/invoice_3.txt` | Campus Print & Notice Center, Chennai | `CPN-8890` | 2026-12-15 | Rs. 850.00 | Printed Student Shortfall Warning Letters |
| Sample 4 | `samples/invoice_4.txt` | Sri Balaji Computer & Lab Supplies | `SBC-00912` | 01/12/2026 | ₹3,540 (Inclusive of GST) | USB RFID/Barcode Attendance Scanner |
| Sample 5 | `samples/invoice_5.txt` | Dept. Office Stationery & Records Store | `DOS-551` | 16.12.2026 | Rs 1,200/- | Attendance Registers & Parent Envelopes |

---

## 4. Gemini vs. ChatGPT Extraction Comparison (5 Samples)
* **Gemini Behavior:** Extracted all 5 project invoices accurately into a single JSON array, preserving the exact currency symbols (`Rs.`, `INR`, `₹`) and original date formats from each receipt.
* **ChatGPT Behavior:** Extracted all 5 project invoices accurately, but automatically standardized dates into `YYYY-MM-DD` format and removed trailing notes like `(Inclusive of GST)` in Sample 4 unless explicitly instructed to keep exact strings.
* **Key Bug & Fix in `file_extraction.py`:** The initial AI-generated regex only matched `Invoice No:`, returning `"Not Found"` for `Bill Number:` (Sample 2), `Ref No:` (Sample 3), and `Memo No:` (Sample 5). Updating the regex pattern to `(?:Invoice No|Bill Number|Ref No|Invoice #|Memo No):` fixed extraction across all 5 vendor formats.

---

## 5. Key Takeaways
* Testing on **5 diverse project invoices** instead of 1 immediately exposes label and currency variations across vendors.
* Comparing **Gemini** and **ChatGPT** on the exact same dataset highlights why strict schema and formatting instructions are essential when building reliable AI data pipelines.
