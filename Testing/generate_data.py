import pandas as pd
import numpy as np
import time

def generate_massive_csv(filename, num_rows):
    print(f"[*] Generating {num_rows:,} rows of test data. Please wait...")
    start_time = time.time()
    
    # Fast generation using NumPy arrays
    user_ids = np.arange(1, num_rows + 1)
    
    # Generate random strings for names and emails
    names = ["User_" + str(i) for i in range(num_rows)]
    domains = ["@company.com", "@enterprise.net", "@startup.io", "@test.org"]
    emails = ["user" + str(i) + np.random.choice(domains) for i in range(num_rows)]
    
    # Generate random 10-digit phones (Explicitly setting 64-bit integer to prevent Windows crash)
    phones = np.random.randint(1000000000, 9999999999, size=num_rows, dtype=np.int64)
    
    # Non-sensitive data
    salaries = np.random.randint(50000, 150000, size=num_rows)
    departments = np.random.choice(["Engineering", "HR", "Sales", "Marketing", "Finance"], size=num_rows)
    
    # Build DataFrame
    df = pd.DataFrame({
        'UserID': user_ids,
        'Name': names,
        'Email': emails,
        'Phone': phones,
        'Department': departments,
        'Salary': salaries
    })
    
    # Save to CSV
    df.to_csv(filename, index=False)
    
    elapsed = time.time() - start_time
    print(f"[+] Done! Saved {filename} in {elapsed:.2f} seconds.")
    print(f"[+] File size is roughly {num_rows * 60 / (1024*1024):.2f} MB.")

if __name__ == "__main__":
    # Generate 500,000 rows
    # Make sure the path matches where you want to save it!
    generate_massive_csv("../data/massive_dataset.csv", 500000)