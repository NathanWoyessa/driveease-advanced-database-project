# Assignment 4: Analytics and Cloud Deployment

**Course:** DBAD-4000-BSA – Advanced Database  
**Institution:** Southern Alberta Institute of Technology (SAIT)  
**Semester:** Fall 2026  
**Group:** 4  
**Project:** DriveEase

## 1. Project Overview

This project extends the DriveEase vehicle rental database developed in previous project phases. The goal of Assignment 4 is to use the existing rental data to support business analysis, create visualizations, configure cloud database deployment, and demonstrate database recovery through a backup and restore process.

The project uses PostgreSQL for database management, Python for data extraction and quality analysis, Tableau for visualizations, and NeonDB as the cloud database platform.

The project focuses on analyzing vehicle rental revenue, customer activity, and transaction patterns while demonstrating database backup, recovery, and cloud deployment practices.

## 2. Technologies and Tools

| Technology | Version / Details | Purpose |
|---|---|---|
| PostgreSQL | 18 | Relational database management |
| Python | 3.x | ETL and data quality processing |
| Pandas | Version to verify | Data extraction and analysis |
| NumPy | Version to verify | Data validation and numerical processing |
| SQLAlchemy | Version to verify | Database connectivity |
| Psycopg2 | Version to verify | PostgreSQL connectivity |
| pgvector | Used in project | Vector data support |
| python-dotenv | Used in project | Environment variable configuration |
| Tableau | Desktop workbook | Analytics dashboards |
| NeonDB | Cloud PostgreSQL | Cloud database deployment |
| pgAdmin | Used for backup and restore | Database administration |
| GitHub | Repository hosting | Version control and project files |

Exact software and package versions should be confirmed on the machine used to run the project.

## 3. Repository Structure

The project files are organized as follows:

```text
advanceddb_project/
│
├── Phase4_Analytics_Cloud/
│   │
│   ├── Source_Data/
│   │   ├── customer.csv
│   │   ├── vehicle.csv
│   │   ├── rental.csv
│   │   ├── reservation.csv
│   │   ├── payment.csv
│   │   ├── location.csv
│   │   ├── empolyee.csv
│   │   ├── insurance.csv
│   │   ├── maintaince.csv
│   │   ├── searches.csv
│   │   ├── vehicle_vectors.csv
│   │   └── Other vehicle datasets
│   │
│   ├── ETL/
│   │   └── ETLprocess.py
│   │
│   ├── Analytics_Dashboard/
│   │   ├── tableau_visualization.twb
│   │   ├── Compare vehicle revenue by age.png
│   │   ├── Number of transaction by location by day.png
│   │   └── Total Revenue by Trip Lenght.png
│   │
│   └── Cloud_Deployment/
│       ├── count_rows.sql
│       ├── break_table.sql
│       ├── Backup/
│       └── Evidence/
│
├── Previous_Phases/
│   ├── Phase2/
│   └── Phase3/
│
└── README.md
```

## 4. Environment Setup and Configuration

### Prerequisites

The following software and tools are required:

- PostgreSQL 18
- Python 3
- pgAdmin
- Tableau Desktop
- Access to the NeonDB cloud database

### Python Dependencies

Install the Python packages required by the ETL script:

```bash
pip install pandas numpy psycopg2-binary sqlalchemy pgvector python-dotenv
```

### Database Setup

The previous project phases contain the SQL scripts used to construct and extend the DriveEase database.

The relevant scripts are located in:

```text
Previous_Phases/Phase2/
Previous_Phases/Phase3/
```

These scripts include the initial database construction, vehicle inheritance, JSONB implementation, vehicle description vectors, and vehicle search functionality.

To rebuild the original database:

1. Create a PostgreSQL database for DriveEase.
2. Open the SQL scripts from the previous project phases.
3. Execute them in the appropriate project order.
4. Verify that the required tables and extensions are available before running the ETL process.

### Database Credentials

The ETL script uses environment variables to configure its PostgreSQL connection.

The following variables are required:

```text
PG_USER
PG_PASSWORD
PG_DATABASE
```

The following variables are optional and have defaults:

```text
PG_HOST=localhost
PG_PORT=5432
PG_SCHEMA=public
```

These values can be supplied through a `.env` file or environment variables.

Example `.env` configuration:

```text
PG_USER=your_username
PG_PASSWORD=your_password
PG_HOST=your_host
PG_PORT=5432
PG_DATABASE=your_database
PG_SCHEMA=public
```

**Security requirements:**

- Never commit `.env` files to GitHub.
- Never publish database passwords or connection strings.
- Use environment variables to supply credentials.
- Use secure database connections when accessing the cloud database.

### Running the ETL Process

From the project directory, run:

```bash
python Phase4_Analytics_Cloud/ETL/ETLprocess.py
```

The script connects to the configured PostgreSQL database, extracts records from the available operational tables, performs data profiling and validation, and exports CSV files and data-quality reports.

The output is saved in an `output/` directory containing:

- Extracted table data under `output/data/`.
- Data quality issues under `output/reports/data_quality_issues.csv`.
- Table summaries under `output/reports/table_summary.csv`.

## 5. ETL Process and Data Quality

The ETL process is implemented in Python using Pandas, SQLAlchemy, and PostgreSQL connectivity.

### Extract

The script extracts records from the available DriveEase database tables, including:

- Location
- Customer
- Employee
- Vehicle
- Reservation
- Rental
- Payment
- Maintenance
- Searches
- Vehicle vectors
- Vehicle categories
- Vehicle feature catalog
- Insurance

Tables that are not present in the connected database are skipped.

### Transform and Validate

The script performs data profiling and validation checks, including:

- Identifying duplicate records.
- Detecting duplicate primary keys.
- Identifying unexpected NULL values in non-nullable columns.
- Detecting empty or whitespace-only text values.
- Validating customer email formats.
- Checking vehicle manufacturing years and daily rental rates.
- Checking vehicle status values against the expected categories.
- Validating vehicle specification JSON.
- Checking reservation and rental date consistency.
- Checking odometer readings.
- Validating payment amounts and maintenance costs.
- Checking insurance date ranges.
- Validating vector embeddings for their expected dimensions and numerical values.

Potential issues are recorded in a CSV report for review.

### Load and Output

The script exports the extracted data into CSV files and generates data-quality reports.

**Important:** The current `ETLprocess.py` script performs extraction, profiling, validation, and CSV export. It does not itself create a separate dimensional warehouse or load transformed records into fact and dimension tables.

## 6. Analytics Dashboard

Tableau is used to visualize information from the DriveEase database and support business analysis.

The Tableau workbook is located at:

```text
Phase4_Analytics_Cloud/Analytics_Dashboard/tableau_visualization.twb
```

The project contains three dashboard visualizations.

### Vehicle Revenue by Customer Age

<escape>Compare vehicle revenue by age.png</escape>

This visualization compares vehicle revenue across customer age groups. It helps identify differences in rental revenue associated with customer demographics and can support customer targeting and marketing decisions.

### Transactions by Location and Day

<escape>Number of transaction by location by day.png</escape>

This visualization examines transaction activity across locations and days. It helps identify differences in rental demand and can support decisions about vehicle availability and location-level operations.

### Total Revenue by Trip Length

<escape>Total Revenue by Trip Lenght.png</escape>

This visualization compares total revenue across trip lengths. It helps identify which rental durations contribute most to revenue and can support rental pricing and service decisions.

The dashboard screenshots are stored in the `Analytics_Dashboard/` directory.

## 7. Cloud Deployment

NeonDB is used as the cloud PostgreSQL platform for the DriveEase database.

The cloud deployment allows the database to be accessed remotely without requiring every team member to host a separate local database instance.

Database connectivity is configured through PostgreSQL connection credentials.

The cloud deployment evidence is stored in:

```text
Phase4_Analytics_Cloud/Cloud_Deployment/
```

### Database Row Count Checks

The project includes the following SQL script:

```text
Cloud_Deployment/count_rows.sql
```

It queries PostgreSQL's table statistics to display estimated row counts for user tables.

**Note:** The query uses `pg_stat_user_tables.n_live_tup`, which provides estimated counts rather than guaranteed exact row counts. Exact counts can instead be obtained using `COUNT(*)` queries.

### Cloud Database Testing

The project includes:

```text
Cloud_Deployment/break_table.sql
```

This script modifies the location table with test values to simulate corrupted data.

The cloud deployment evidence includes screenshots showing database states before and after the test, along with restore-related evidence.

## 8. Backup and Restore Process

A database backup and restore process was performed to demonstrate recovery after data corruption.

The backup and supporting evidence are stored in:

```text
Cloud_Deployment/Backup/
Cloud_Deployment/Evidence/
```

The recovery process involved:

1. Creating a backup of the cloud database using pgAdmin.
2. Recording the original database state.
3. Modifying the location table using the provided test SQL script.
4. Verifying that the database contained the test data.
5. Restoring the database from the backup.
6. Checking that the original data was recovered.

The evidence directory contains screenshots documenting the database state and restore process.

The original and restored database states should be compared using the same verification queries to confirm recovery.

## 9. Security Considerations

The project considers the following database security practices:

- **Access Control:** Database access should be restricted to authorized users.
- **Credential Protection:** Passwords and connection details should be stored securely and excluded from the GitHub repository.
- **Encryption in Transit:** Secure connections should be used when communicating with the cloud database.
- **Backups:** Database backups should be maintained to support recovery from accidental data modification or loss.
- **Recovery Testing:** Restoring backups and verifying recovered data helps demonstrate that backups are usable.

## 10. Team Contributions

| Team Member | Contribution |
|---|---|
| Saihaj Mann | Tableau visualization and dashboard development |
| Vivek Patel | Database schema and ETL development |
| Nathan Woyessa | GitHub repository creation and organization |
| Kyle Ince | Documentation and technical report |

## 11. AI Disclosure

ChatGPT (OpenAI) was used exclusively to assist with drafting and organizing the README documentation. The README content was based on the existing project files and assignment requirements.

The database implementation, ETL code, visualizations, cloud database work, and backup and restore activities were completed by the project group.

---

**Assignment:** Assignment 4 – Analytics and Cloud Deployment  
**Course:** DBAD-4000-BSA – Advanced Database  
**Institution:** Southern Alberta Institute of Technology (SAIT)  
**Semester:** Fall 2026  
**Group:** 4