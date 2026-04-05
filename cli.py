import argparse
import json
import sys
from anonymizer import DataAnonymizer

def main():
    parser = argparse.ArgumentParser(
        description="Enterprise Data Anonymizer Pipeline - Sanitize PII for Developer Testing"
    )
    
    parser.add_argument("-i", "--input", required=True, help="Path to input dataset (CSV/JSON)")
    parser.add_argument("-o", "--output", required=True, help="Path to output sanitized dataset")
    parser.add_argument("-c", "--columns", required=True, nargs='+', help="Space-separated list of columns to mask (e.g., Email Phone SSN)")
    parser.add_argument("-a", "--audit", default="audit_log.json", help="Path to save the compliance audit log")

    args = parser.parse_args()

    print(f"[*] Initializing pipeline for {args.input}...")
    
    pipeline = DataAnonymizer(
        input_path=args.input, 
        output_path=args.output, 
        columns_to_mask=args.columns
    )

    try:
        # Run the pipeline
        audit_data = pipeline.process()
        
        # Save Audit Log
        with open(args.audit, 'w') as log_file:
            json.dump(audit_data, log_file, indent=4)
            
        print(f"[+] Success! Processed {audit_data['records_processed']} records in {audit_data['processing_time_seconds']}s.")
        print(f"[+] Compliance audit log saved to: {args.audit}")
        
    except Exception as e:
        print(f"[-] Pipeline Failed: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()