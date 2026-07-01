# Threat Intelligence Aggregator

A Flask-based web application that analyzes uploaded files to identify **Indicators of Compromise (IOCs)** such as IP addresses, domains, URLs, email addresses, and file hashes. The application normalizes indicators, performs correlation, generates statistics, creates downloadable blocklists, and produces a threat intelligence report.

---

## Features

- Upload threat intelligence files
- Supports multiple file formats:
  - CSV (.csv)
  - TXT (.txt)
  - JSON (.json)
  - Excel (.xlsx)
  - Word (.docx)
  - PDF (.pdf)
- Detects:
  - IP Addresses
  - Domains
  - URLs
  - Email Addresses
  - MD5/SHA Hashes
- IOC Normalization
- IOC Correlation
- Threat Statistics Dashboard
- Search and Filter Indicators
- Download Blocklists
- Download Threat Intelligence Report
- Handles files with and without IOCs
- Displays uploaded file name

---

## Technologies Used

- Python
- Flask
- HTML
- CSS
- Bootstrap
- JavaScript
- OpenPyXL
- python-docx
- pdfplumber

---

## Project Structure

```
Threat-Intelligence-Aggregator/
│
├── app.py
├── report_generator.py
├── requirements.txt
│
├── modules/
│   ├── parser.py
│   ├── validator.py
│   ├── normalizer.py
│   ├── correlator.py
│   ├── statistics.py
│   └── blocklist.py
│
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── upload.html
│   ├── dashboard.html
│   └── report.html
│
├── static/
│   ├── css/
│   └── images/
│
├── uploads/
├── output/
├── reports/
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/Threat-Intelligence-Aggregator.git
```

Go to the project folder:

```bash
cd Threat-Intelligence-Aggregator
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000
```

---

## Supported File Types

| File Type | Supported |
|-----------|-----------|
| CSV | ✅ |
| TXT | ✅ |
| JSON | ✅ |
| XLSX | ✅ |
| DOCX | ✅ |
| PDF | ✅ |

---

## Workflow

1. Upload a supported file.
2. Extract text from the file.
3. Detect Indicators of Compromise (IOCs).
4. Normalize duplicate indicators.
5. Classify IOC types.
6. Perform IOC correlation.
7. Generate statistics.
8. Create downloadable blocklists.
9. Generate a threat intelligence report.
10. Display the results on the dashboard.

---

## Example IOCs

```
8.8.8.8
malicious-example.com
https://malicious-example.com/login
user@example.com
44d88612fea8a8f36de82e1278abb02f
```

---

## Project Screenshots

Add screenshots of:

- Home Page
- Upload Page
- Dashboard
- Statistics
- Correlation Results
- Blocklist Downloads
- Threat Report

---

## Future Enhancements

- Real-time threat feed integration
- VirusTotal API integration
- MalwareBazaar integration
- Interactive charts and graphs
- User authentication
- IOC severity scoring
- Threat history database

---

## Author

**Mounika**

---

## License

This project is developed for educational purposes.
