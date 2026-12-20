from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent
INPUT = BASE / "input" / "practice-data.csv"
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

REQUIRED = ["timestamp", "sensor_id", "watts", "voltage", "status"]
ALLOWED_STATUS = {"open", "pending", "closed"}

def validate_record(record):
    errors = []
    timestamp = record.get("timestamp")
    if pd.isna(timestamp) or str(timestamp).strip() == "":
        errors.append("Missing timestamp")
    else:
        try:
            pd.to_datetime(timestamp, utc=True, errors="raise")
        except Exception:
            errors.append("Invalid timestamp")

    sensor_id = record.get("sensor_id")
    if pd.isna(sensor_id) or str(sensor_id).strip() == "":
        errors.append("Missing sensor_id")

    for field in ("watts", "voltage"):
        try:
            value = float(record.get(field))
            if pd.isna(value) or value < 0:
                errors.append(f"Invalid {field}")
        except (TypeError, ValueError):
            errors.append(f"Invalid {field}")

    status = record.get("status")
    if pd.isna(status) or str(status).strip().lower() not in ALLOWED_STATUS:
        errors.append("Invalid status")
    return errors

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Input file not found: {INPUT}")
    df = pd.read_csv(INPUT, dtype={"sensor_id": "string"})
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")
    if df.empty:
        raise ValueError("Input file is empty")

    valid, invalid, audit = [], [], []
    for _, row in df.iterrows():
        record = row.to_dict()
        errors = validate_record(record)
        audit_record = dict(record)
        audit_record["validation_result"] = "Valid" if not errors else "Invalid"
        audit_record["validation_message"] = "; ".join(errors) if errors else "No errors"
        audit.append(audit_record)
        (valid if not errors else invalid).append(record)

    pd.DataFrame(valid, columns=REQUIRED).to_csv(OUT / "processed-data.csv", index=False)
    pd.DataFrame(invalid, columns=REQUIRED).to_csv(OUT / "invalid-data.csv", index=False)
    pd.DataFrame(audit).to_csv(OUT / "validation-log.csv", index=False)

    print(f"Input records: {len(df)}")
    print(f"Valid records: {len(valid)}")
    print(f"Invalid records: {len(invalid)}")
    print("Created: processed-data.csv, invalid-data.csv, validation-log.csv")

if __name__ == "__main__":
    main()
