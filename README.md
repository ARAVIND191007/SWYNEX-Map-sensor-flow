# SWYNEX Internship – Task 01: Map Sensor Flow

## Project Overview

This project is part of the SWYNEX Technologies IoT Internship – Project-Based Learning program.

The objective of this task is to map the flow of simulated energy-monitoring sensor data from input files through validation and processing to storage and display.

**Note:** This is a simulated practice project using fictional data. It does not connect to real sensors or production systems.

## Objectives

- Understand the flow of IoT sensor data.
- Analyze the provided practice dataset.
- Validate incoming sensor records.
- Separate valid and invalid records.
- Maintain validation logs for traceability.
- Design an architecture diagram showing the sensor-to-storage-and-display flow.

## Technologies Used

- Python
- Google Colab
- Pandas
- Matplotlib
- CSV
- JSON

## Input Data

The practice dataset contains 160 records with the following five fields:

  Field             Description 

| `timestamp` | Date and time of the reading |
| `sensor_id` | Unique sensor identifier |
| `watts`     | Power reading |
| `voltage`   | Voltage reading |
| `status`    | Record status |

Input files:
- `practice-data.csv`
- `data-dictionary.csv`
- `mock-input.json`

## System Architecture

The simulated data flow is:

1. Simulated sensor data
2. Input files (CSV / JSON)
3. Data processing using Python and Pandas
4. Data validation
5. Separation of valid and invalid records
6. Storage of processed data and validation logs
7. Display and review of results

Architecture diagram: `architecture.png`

## Data Validation

The following project-defined validation assumptions were applied:

- Timestamp must be present and parseable.
- Sensor ID must not be empty.
- Watts must be numeric and non-negative.
- Voltage must be numeric and non-negative.
- Status must be one of `open`, `pending`, or `closed`.

These are assumptions used for this practice implementation, not confirmed production requirements from SWYNEX.

## Validation Results

The original practice dataset was tested.

- Total records: 160
- Valid records: 160
- Invalid records: 0

### Test Cases

| Test Case | Input Condition | Expected Result | Observed Result |
|---|---|---|---|
| Test 1 | Normal sensor record | Valid | Valid |
| Test 2 | Negative watts value | Invalid | Invalid |
| Test 3 | Missing timestamp and unknown status | Invalid | Invalid |
| Test 4 | Empty input file | Error message | Input file is empty |
| Test 5 | Missing input data | Error message | Input data is missing |

## Output Files

The pipeline generates the following files:

- `processed-data.csv` – Valid sensor records.
- `invalid-data.csv` – Records that failed validation.
- `validation-log.csv` – Validation status and error messages for records.
- `swynex-pipeline-outputs.zip` – ZIP archive containing the generated output files.

## Project Structure

```text
swynex-map-sensor-flow/
│
├── README.md
├── practice-data.csv
├── data-dictionary.csv
├── mock-input.json
├── architecture.png
├── processed-data.csv
├── invalid-data.csv
├── validation-log.csv
├── swynex-pipeline-outputs.zip
└── notebook/
    └── sensor-flow.ipynb
```

*Keep only the files that you actually upload to the repository. Add the notebook if you want reviewers to reproduce the implementation.*

## Assumptions and Limitations

- The project uses fictional practice data.
- No physical sensors or hardware devices are connected.
- Data is processed locally using Python and Pandas.
- Validation rules are based on documented project assumptions.
- No live cloud database or production monitoring system is implemented.

## Conclusion

This project demonstrates a basic simulated IoT energy-monitoring data pipeline, including input handling, data validation, error identification, output generation, and architecture documentation.

It provides practical exposure to the fundamentals of IoT data flow and data-quality management.

---

**Project:** Map Sensor Flow  
**Program:** SWYNEX Technologies – IoT Internship  
**Task:** 01 – Project-Based Learning
