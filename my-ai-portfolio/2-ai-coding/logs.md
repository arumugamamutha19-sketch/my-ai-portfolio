# AI Coding Logs — File Extraction (`file_extraction.py`)

## 1. Objective
Generate a Python file-extraction script (`file_extraction.py`) using AI to parse structured fields (`Vendor`, `Invoice Number`, `Date`, `Total Amount`) from **5 sample invoices**, and compare extraction consistency across **Gemini** and **ChatGPT**.

---

## 2. Prompt Used to Generate `file_extraction.py`
> **ROLE:** You are a Python developer building data-extraction utilities.  
> **TASK:** Write a Python script named `file_extraction.py` that reads 5 plain-text invoice files from a `samples/` folder and extracts `vendor`, `invoice_number`, `date`, and `total_amount`.  
> **CONTEXT:** The invoices come from different Indian vendors with varied field labels (`Invoice No`, `Bill Number`, `Ref No`, `Invoice #`, `Memo No`) and currency formats (`Rs.`, `INR`, `₹`).  
> **INSTRUCTIONS / CONSTRAINTS:** Use standard Python libraries (`glob`, `json`, `os`, `re`) with no external paid API dependencies so it runs locally offline.  
> **FORMAT:** Output clean, formatted JSON to the console.

---

## 3. Sample Invoice Data (5 Samples)

| Sample | File | Vendor | Invoice No. | Date | Total Amount |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Sample 1 | `samples/invoice_1.txt` | Sri Balaji Electronics Pvt Ltd, Chennai | `INV-2026-101` | 12-12-2026 | Rs. 3,186 |
| Sample 2 | `samples/invoice_2.txt` | Kovai Office Supplies, Coimbatore | `KOS/26/442` | 14 Dec 2026 | INR 2,124 |
| Sample 3 | `samples/invoice_3.txt` | GreenLeaf Cafe & Catering, Perumbakkam | `GL-8890` | 2026-12-15 | Rs. 3150.00 |
| Sample 4 | `samples/invoice_4.txt` | Apex Cloud Services India, Bengaluru | `APX-00912` | 01/12/2026 | ₹4,720 (Inclusive of GST) |
| Sample 5 | `samples/invoice_5.txt` | Bharath Book House, Tambaram | `BBH-551` | 16.12.2026 | Rs 2,400/- |

---

## 4. Gemini vs. ChatGPT Extraction Comparison (5 Samples)
* **Gemini Behavior:** Extracted all 5 invoices accurately into a single JSON array, preserving the exact currency symbols (`Rs.`, `INR`, `₹`) and original date strings from each receipt.
* **ChatGPT Behavior:** Extracted all 5 invoices accurately, but automatically normalized dates into `YYYY-MM-DD` format and stripped extra text like `(Inclusive of GST)` from Sample 4 unless explicitly instructed to keep raw strings.
* **Key Fix in `file_extraction.py`:** Initially, the regex only checked for `Invoice No:` and missed `Bill Number:`, `Ref No:`, and `Memo No:`. Updating the pattern to `(?:Invoice No|Bill Number|Ref No|Invoice #|Memo No):` fixed extraction across all 5 vendor formats.

---

## 5. Key Takeaways
* Testing on **5 diverse samples** instead of 1 immediately exposes label variations across real-world invoices.
* Different AI models (Gemini vs. ChatGPT) make different formatting assumptions unless strict output rules are specified in the prompt.
