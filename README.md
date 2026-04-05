Enterprise Data Anonymizer Pipeline

An automated, high-performance Command Line Interface (CLI) utility engineered to sanitize multi-format enterprise datasets. This tool dynamically masks Personally Identifiable Information (PII) to ensure secure, GDPR-compliant data sharing for developer testing and local environments.

--------------------------------------------------
Key Features
--------------------------------------------------
* Intelligent Masking Engine: Automatically applies contextual redaction (e.g., partial email masking) and irreversible cryptographic hashing (SHA-256) for critical identifiers like SSNs and User IDs.
* High-Performance Architecture: Utilizes the pyarrow backend engine for ultra-fast I/O operations, capable of processing hundreds of thousands of records in seconds.
* Multi-Format Support: Seamlessly ingests and exports both .csv and .json datasets.
* Automated Audit Trails: Generates robust JSON compliance logs detailing processing times, masked columns, and record counts to satisfy security audits.

--------------------------------------------------
Technology Stack
--------------------------------------------------
* Language: Python
* Data Processing: Pandas, NumPy, PyArrow
* Cryptography: hashlib (SHA-256)
* CLI Architecture: argparse

--------------------------------------------------
Installation
--------------------------------------------------
1. Clone the repository:
   git clone https://github.com/yourusername/data-anonymizer-pipeline.git
   cd data-anonymizer-pipeline

2. Install the required dependencies:
   pip install pandas pyarrow numpy

--------------------------------------------------
Usage
--------------------------------------------------
The pipeline is operated via a simple CLI. You define the input, output, and the specific columns that contain sensitive data.

Basic Command:
python anonymizer_pipeline.py -i <input_file> -o <output_file> -c <Column1> <Column2> -a <audit_log_path>

Example Execution:
python anonymizer_pipeline.py -i data/production_users.csv -o data/safe_testing_data.csv -c Name Email Phone SSN -a audit_logs/log_01.json

--------------------------------------------------
Performance & Scalability
--------------------------------------------------
This tool is designed with enterprise scalability in mind. It includes a synthetic data generator to benchmark performance under heavy loads.

Benchmark Results:
* Dataset Size: 500,000 records (~30 MB CSV)
* Target Columns Masked: 4 (Name, Email, Phone, UserID)
* Hardware: Standard consumer-grade CPU
* Processing Time: ~2.5 - 4.0 seconds

To run the speed test yourself:
python generate_data.py
python anonymizer_pipeline.py -i data/massive_dataset.csv -o data/sanitized_massive.csv -c Name Email Phone UserID -a data/audit_massive.json

--------------------------------------------------
Compliance Audit Log Example
--------------------------------------------------
For every successful run, the tool outputs an unalterable proof of sanitization.

{
    "timestamp": "2026-04-05T14:32:10.123456",
    "input_file": "data/massive_dataset.csv",
    "output_file": "data/sanitized_massive.csv",
    "records_processed": 500000,
    "target_columns": [
        "Name",
        "Email",
        "Phone",
        "UserID"
    ],
    "columns_successfully_masked": 4,
    "processing_time_seconds": 3.1415,
    "compliance_status": "GDPR_COMPLIANT"
}