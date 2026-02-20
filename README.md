# Fish Market ETL Pipeline (AWS S3 + Python)

A modular **ETL (Extract, Transform, Load) data pipeline** built in Python that processes fish market datasets stored in AWS S3.  
The pipeline extracts multiple CSV files, performs aggregation using pandas, and uploads the transformed dataset back to S3.
A separate notebook was used to experiment
with data transformations before implementing the final ETL pipeline.

---

# Project Objectives

- Extract multiple CSV datasets from an AWS S3 bucket  
- Combine datasets into a unified pandas DataFrame  
- Perform transformations and aggregations by fish species  
- Calculate average fish measurements:
  - Weight
  - Length (1, 2, 3)
  - Height
  - Width  
- Load the transformed dataset back to S3 as a CSV file  
- Implement structured error handling for robust execution  
- Design the pipeline using a clean, modular ETL structure  

---

# Tech Stack

- Python
- pandas
- boto3 (AWS SDK for Python)
- AWS S3

---

# How the Pipeline Works

### 1. Extract
- Connects to AWS S3 using boto3  
- Downloads multiple CSV files  
- Converts them into pandas DataFrames  
- Combines them into a single dataset  

### 2. Transform
- Groups data by **Species**
- Computes average values for each measurement
- Outputs a clean aggregated DataFrame

### 3. Load
- Converts the transformed DataFrame into CSV format
- Uploads it to a specified S3 bucket path

---

# Example Output

| Species | avg_weight | avg_length1 | avg_length2 | avg_length3 | avg_height | avg_width |
|--------|------------|-------------|-------------|-------------|------------|----------|
| Bream  | 621.0      | 33.3        | 36.6        | 41.4        | 18.7       | 6.2      |
| Pike   | 721.9      | 46.0        | 48.2        | 52.3        | 11.6        | 5.7      |

---

# Dependencies

- python 3.14.2
- boto3 1.42.49
- pandas 3.0.0

---

# Author
M. Sima