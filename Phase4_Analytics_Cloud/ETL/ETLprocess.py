
import os
import re
import pandas as pd
import json
import numpy as np

# Important?
import psycopg2

from pgvector.sqlalchemy import Vector
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL, inspect, text

from sqlalchemy.dialects.postgresql.base import ischema_names

ischema_names["vector"] = Vector

#
# Support functions
#

# Validate vehicle specifications
def validate_specifications(value):

    if value is None:
        return False

    if isinstance(value, (float, np.floating)) and np.isnan(value):
        return False

    try:
        # PostgreSQL JSON may already be returned as a dictionary
        data = json.loads(value) if isinstance(value, str) else value

        if not isinstance(data, dict):
            return False

        required = ["safety", "comfort", "technology"]

        return all(key in data for key in required)

    except (ValueError, TypeError):
        return False

#Validate vectors
def validate_embedding(value):

    try:
        vector = json.loads(value) if isinstance(value, str) else value

        if not isinstance(vector, list):
            return False

        if len(vector) != 384:
            return False

        vector = np.asarray(vector, dtype=float)

        return np.isfinite(vector).all()

    except (ValueError, TypeError):
        return False

def normalize_for_comparison(value):
    """Convert complex values into hashable representations."""

    if isinstance(value, (dict, list)):
        return json.dumps(
            value,
            sort_keys=True,
            default=str
        )

    if isinstance(value, np.ndarray):
        return json.dumps(value.tolist(), default=str)

    return value


def get_duplicate_mask(df):
    """Find duplicate rows, including rows containing JSON values."""

    comparable_df = df.apply(
        lambda column: column.map(normalize_for_comparison)
    )

    return comparable_df.duplicated(keep=False)

# --------------------------------------------------
# 1. Configuration
# --------------------------------------------------

load_dotenv()

url = URL.create(
    "postgresql+psycopg2",
    username=os.environ["PG_USER"],
    password=os.environ["PG_PASSWORD"],
    host=os.getenv("PG_HOST", "localhost"),
    port=int(os.getenv("PG_PORT", "5432")),
    database=os.environ["PG_DATABASE"]
)

engine = create_engine(url)

SCHEMA = os.getenv("PG_SCHEMA", "public")

OUTPUT = "output"
DATA_DIR = os.path.join(OUTPUT, "data")
REPORT_DIR = os.path.join(OUTPUT, "reports")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

# Operational tables from driveease_db
TABLES = [# Add all tables here
    "location",
    "customer",
    "employee",
    "vehicle",
    "reservation",
    "rental",
    "payment",
    "maintenance",
    "searches",
    "vehicle_vectors",
    "suv",
    "compact_vehicle",
    "economy_vehicle",
    "vehicle_feature_catalog",
    "insurance"
]

issues = []
summaries = []


# --------------------------------------------------
# 2. Issue reporting helper
# --------------------------------------------------

def report_issue(table, df, mask, column, description):

    if column not in df.columns:
        return

    mask = pd.Series(
        mask,
        index=df.index
    ).fillna(False).astype(bool)

    pk = PRIMARY_KEYS.get(table)

    for idx in df.index[mask]:

        record_id = (
            df.at[idx, pk]
            if pk and pk in df.columns
            else idx
        )

        issues.append({
            "table": table,
            "record_id": record_id,
            "column": column,
            "issue": description,
            "value": str(df.at[idx, column])
        })


# --------------------------------------------------
# 3. Primary keys
# --------------------------------------------------

PRIMARY_KEYS = {
    "location": "location_id",
    "customer": "customer_id",
    "employee": "employee_id",
    "vehicle": "vehicle_id",
    "reservation": "reservation_id",
    "rental": "rental_id",
    "payment": "payment_id",
    "maintenance": "maintenance_id",
    "searches": "id",
    "vehicle_vectors": "id",
    "suv": "vehicle_id",
    "compact_vehicle": "vehicle_id",
    "economy_vehicle": "vehicle_id",
    "vehicle_feature_catalog": "feature_code",
    "insurance": "insurance_id"
}


# --------------------------------------------------
# 4. Extract and profile
# --------------------------------------------------

inspector = inspect(engine)
available_tables = set(inspector.get_table_names(schema=SCHEMA))

with engine.connect() as connection:

    for table in TABLES:

        if table not in available_tables:
            print(f"Skipping missing table: {table}")
            continue

        preparer = engine.dialect.identifier_preparer
        table_name = preparer.quote(table)
        schema_name = preparer.quote_schema(SCHEMA)

        query = f"SELECT * FROM {schema_name}.{table_name}"

        df = pd.read_sql_query(text(query), connection)

        print(f"Extracted {table}: {len(df)} records")

        # Basic profiling
        duplicate_mask = get_duplicate_mask(df)

        summaries.append({
            "table": table,
            "rows": len(df),
            "columns": len(df.columns),
            "duplicate_rows": int(duplicate_mask.sum()),
            "missing_cells": int(df.isna().sum().sum())
        })

        # --------------------------------------------------
        # 5. Generic data-quality checks
        # --------------------------------------------------

        for column in df.columns:

            # Null values in NOT NULL columns
            nullable = {
                c["name"]: c["nullable"]
                for c in inspector.get_columns(table, schema=SCHEMA)
            }

            if not nullable.get(column, True):
                report_issue(
                    table, df,
                    df[column].isna(),
                    column,
                    "Unexpected NULL value"
                )

            # Empty strings in text columns
            if df[column].dtype == "object":
                blank = df[column].map(
                    lambda x: isinstance(x, str) and not x.strip()
                )

                report_issue(
                    table, df, blank,
                    column, "Empty or whitespace-only value"
                )

        # Duplicate primary keys
        pk = PRIMARY_KEYS.get(table)

        if pk and pk in df.columns:
            report_issue(
                table, df,
                df[pk].duplicated(keep=False),
                pk, "Duplicate primary key"
            )

        # Duplicate complete records
        if len(df.columns) > 0:
            report_issue(
                table,
                df,
                duplicate_mask,
                pk if pk and pk in df.columns else df.columns[0],
                "Duplicate complete record"
            )

        # --------------------------------------------------
        # 6. Table-specific validation
        # --------------------------------------------------

        if table == "customer":

            if "email" in df.columns:
                invalid = ~df["email"].fillna("").str.match(
                    r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
                )

                report_issue(
                    table, df, invalid,
                    "email", "Potentially invalid email format"
                )

        elif table == "vehicle":

            if "vehicle_year" in df.columns:
                report_issue(
                    table, df,
                    ~df["vehicle_year"].between(2000, 2035),
                    "vehicle_year", "Vehicle year outside allowed range"
                )

            if "daily_rate" in df.columns:
                report_issue(
                    table, df,
                    df["daily_rate"] <= 0,
                    "daily_rate", "Daily rate must be positive"
                )

            if "vehicle_status" in df.columns:
                allowed = [
                    "Available", "Reserved",
                    "Rented", "Maintenance"
                ]

                report_issue(
                    table, df,
                    ~df["vehicle_status"].isin(allowed),
                    "vehicle_status", "Unknown vehicle status"
                )

            if "specifications" in df.columns:

                invalid = ~df["specifications"].apply(
                    validate_specifications
                )

                report_issue(
                    table,
                    df,
                    invalid,
                    "specifications",
                    "Invalid vehicle specifications JSON"
                )

        elif table == "reservation":

            report_issue(
                table, df,
                df["return_date"] <= df["pickup_date"],
                "return_date", "Return date must follow pickup date"
            )

        elif table == "rental":

            report_issue(
                table, df,
                df["odometer_end"].notna()
                & df["odometer_start"].notna()
                & (df["odometer_end"] < df["odometer_start"]),
                "odometer_end", "Odometer decreased during rental"
            )

            report_issue(
                table, df,
                df["actual_return"].notna()
                & df["actual_pickup"].notna()
                & (df["actual_return"] < df["actual_pickup"]),
                "actual_return", "Return precedes pickup"
            )

        elif table == "payment":

            report_issue(
                table, df,
                df["amount"] <= 0,
                "amount", "Payment amount must be positive"
            )

        elif table == "maintenance":

            report_issue(
                table, df,
                df["cost"] < 0,
                "cost", "Maintenance cost cannot be negative"
            )

        elif table == "insurance":

            report_issue(
                table, df,
                df["end_date"] < df["start_date"],
                "end_date", "Insurance ends before it starts"
            )

        elif table == "searches":

            if "embedding" in df.columns:

                invalid = ~df["embedding"].apply(
                    validate_embedding
                )

                report_issue(
                    table,
                    df,
                    invalid,
                    "embedding",
                    "Invalid search embedding"
                )

        elif table == "vehicle_vectors":

            if "embedding" in df.columns:

                invalid = ~df["embedding"].apply(
                    validate_embedding
                )

                report_issue(
                    table,
                    df,
                    invalid,
                    "embedding",
                    "Invalid search embedding"
                )

        elif table == "vehicle_vectors":

            if "embedding" in df.columns:

                invalid = ~df["embedding"].apply(
                    validate_embedding
                )

                report_issue(
                    table,
                    df,
                    invalid,
                    "embedding",
                    "Invalid vehicle embedding"
                )
        # --------------------------------------------------
        # 7. Export extracted data
        # --------------------------------------------------

        # Do not silently delete records at this stage.
        df.to_csv(
            os.path.join(DATA_DIR, f"{table}.csv"),
            index=False,
            encoding="utf-8-sig"
        )


# --------------------------------------------------
# 8. Export reports
# --------------------------------------------------

issues_df = pd.DataFrame(
    issues,
    columns=["table", "record_id", "column", "issue", "value"]
)

summary_df = pd.DataFrame(summaries)

issues_df.to_csv(
    os.path.join(REPORT_DIR, "data_quality_issues.csv"),
    index=False,
    encoding="utf-8-sig"
)

summary_df.to_csv(
    os.path.join(REPORT_DIR, "table_summary.csv"),
    index=False,
    encoding="utf-8-sig"
)

engine.dispose()

print("\nETL completed!")
print(f"Tables exported: {len(summaries)}")
print(f"Potential issues found: {len(issues_df)}")
print(f"Reports saved in: {REPORT_DIR}")
