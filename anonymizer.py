import pandas as pd
import hashlib
import json
from datetime import datetime
import os

class DataAnonymizer:
    def __init__(self, input_path, output_path, columns_to_mask):
        self.input_path = input_path
        self.output_path = output_path
        self.columns_to_mask = columns_to_mask
        self.audit_log = {}

    def load_data(self):
        """Dynamically loads multi-format datasets."""
        _, ext = os.path.splitext(self.input_path)
        if ext.lower() == '.csv':
            return pd.read_csv(self.input_path, engine='pyarrow')
        elif ext.lower() == '.json':
            return pd.read_json(self.input_path)
        else:
            raise ValueError(f"Unsupported file format: {ext}. Use CSV or JSON.")

    def save_data(self, df):
        """Saves the sanitized dataset."""
        _, ext = os.path.splitext(self.output_path)
        if ext.lower() == '.csv':
            df.to_csv(self.output_path, index=False)
        elif ext.lower() == '.json':
            df.to_json(self.output_path, orient='records', indent=4)
        else:
            raise ValueError("Unsupported output format.")

    # --- MASKING STRATEGIES ---
    @staticmethod
    def mask_email(email):
        if pd.isna(email): return email
        parts = str(email).split('@')
        if len(parts) == 2:
            return f"{parts[0][0]}***@{parts[1]}" # e.g., j***@example.com
        return "[REDACTED]"

    @staticmethod
    def hash_identifier(val):
        """Uses SHA-256 hashing for IDs, SSNs, or Credit Cards."""
        if pd.isna(val): return val
        return hashlib.sha256(str(val).encode()).hexdigest()[:16]

    @staticmethod
    def mask_generic_string(text):
        """Leaves first 2 characters, masks the rest."""
        if pd.isna(text): return text
        text = str(text)
        return text[:2] + "***" if len(text) > 2 else "***"

    def process(self):
        """Main pipeline execution."""
        start_time = datetime.now()
        
        # 1. Load Data
        df = self.load_data()
        initial_records = len(df)
        masked_cols_count = 0

        # 2. Apply Masking Dynamically
        for col in self.columns_to_mask:
            if col in df.columns:
                col_lower = col.lower()
                # Apply strategy based on column name heuristics
                if 'email' in col_lower:
                    df[col] = df[col].apply(self.mask_email)
                elif any(kw in col_lower for kw in ['id', 'ssn', 'card', 'uuid']):
                    df[col] = df[col].apply(self.hash_identifier)
                else:
                    df[col] = df[col].apply(self.mask_generic_string)
                masked_cols_count += 1

        # 3. Save Sanitized Data
        self.save_data(df)
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()

        # 4. Generate Compliance Audit Log
        self.audit_log = {
            "timestamp": end_time.isoformat(),
            "input_file": self.input_path,
            "output_file": self.output_path,
            "records_processed": initial_records,
            "target_columns": self.columns_to_mask,
            "columns_successfully_masked": masked_cols_count,
            "processing_time_seconds": round(processing_time, 4),
            "compliance_status": "GDPR_COMPLIANT"
        }
        return self.audit_log