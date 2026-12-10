# Class Activity 4: Transforming Data into Insights

## Project Overview

This project focuses on transforming retail data into meaningful insights through the design of a PostgreSQL data warehouse and the creation of interactive visualizations using Tableau.

The data warehouse follows a **star schema** to organize retail sales and inventory information. This structure allows data to be analyzed across multiple dimensions, including customers, products, stores, suppliers, and dates.

The project demonstrates how structured data can be used to support retail analytics, inventory monitoring, and business decision-making.

## Technologies Used

| Technology | Version | Purpose |
|---|---|---|
| PostgreSQL | 18 | Database management and data warehouse implementation |
| Python | 3.x | ETL and data integration |
| Pandas | Not specified | Data processing and transformation |
| SQLAlchemy | Not specified | Database connectivity |
| Psycopg2 | Not specified | PostgreSQL database connection |
| Tableau | Desktop / Public | Data visualization and dashboard development |
| NeonDB | Cloud platform | Proposed cloud-hosted PostgreSQL deployment |
| GitHub | Web platform | Project version control and collaboration |

## Environment Setup and Configuration

### Prerequisites

Install the following software:

- PostgreSQL 18
- Python 3
- pgAdmin 4 (recommended for database management)
- Tableau Desktop or Tableau Public

### Install Python Dependencies

Install the required Python packages using:

```bash
pip install pandas sqlalchemy psycopg2-binary
```

### Rebuilding the Warehouse

1. Open PostgreSQL or pgAdmin.
2. Create a new PostgreSQL database named `retail_warehouse`.
3. Connect to the newly created database.
4. Open and execute the SQL script:

```text
sql/retail_warehouse_schema.sql
```

5. The script creates the `retail_dw` schema, including its dimension tables, fact tables, primary keys, foreign keys, and indexes.

**Important:** The SQL script contains DROP TABLE statements to recreate the warehouse. Running it again will remove existing warehouse tables and their data. Back up existing data before rebuilding.

### Database Credentials

The ETL script uses the `DATABASE_URL` environment variable to connect to PostgreSQL.

Database credentials should be supplied through environment variables rather than hardcoded into Python scripts.

For Windows PowerShell, configure the connection using:

```powershell
$env:DATABASE_URL="postgresql+psycopg2://USERNAME:PASSWORD@HOST:5432/DATABASE"
```

Replace the example values with the appropriate database credentials and connection details.

**Credential security requirements:**

- Never commit passwords or database connection strings to GitHub.
- Do not upload `.env` files containing credentials.
- Use environment variables to supply database credentials.
- Use SSL/TLS encryption when connecting to cloud databases.

### Running the ETL Process

After creating the database schema and configuring the database connection, execute:

```bash
python etl/load_retail_data.py
```

The script reads the CSV files from the `data/` directory, transforms the source records, and loads the resulting data into the PostgreSQL warehouse.

The ETL process should be executed against a freshly initialized warehouse to avoid duplicate records.

## Data Warehouse Architecture

The warehouse uses a star schema consisting of two fact tables and five dimension tables.

### Fact Tables

| Table | Description |
|---|---|
| `fact_sales` | Stores retail transaction information, including quantities, prices, discounts, sales totals, costs, and profit. |
| `fact_inventory_snapshot` | Stores inventory information for each product and store at a given date, including stock levels, restocking quantities, and inventory value. |

### Dimension Tables

| Table | Description |
|---|---|
| `dim_date` | Contains date-related attributes such as day, month, quarter, and year. |
| `dim_store` | Contains store information, including location, city, province, and region. |
| `dim_customer` | Contains customer information, including age groups, loyalty tiers, and customer segments. |
| `dim_product` | Contains product information, including category, brand, cost, and supplier association. |
| `dim_supplier` | Contains supplier information and regional details. |

The fact tables reference the dimension tables through foreign keys, allowing analytical queries to combine sales and inventory information across different business dimensions.

The complete warehouse schema is available in:

```text
sql/retail_warehouse_schema.sql
```

## ETL Process and Data Transformations

The ETL process is implemented in Python using Pandas and SQLAlchemy.

The process consists of three main stages:

### Extract

The ETL script reads six CSV datasets containing:

- Customer information
- Product information
- Supplier information
- Store information
- Sales transactions
- Inventory records

### Transform

The transformation process includes:

- Combining sales and inventory dates to generate the date dimension.
- Generating date keys using the YYYYMMDD format.
- Deriving day of the week, month, quarter, and year.
- Mapping source identifiers to warehouse dimension keys.
- Joining sales and inventory records with their corresponding dimension tables.
- Preparing the transformed records for insertion into the warehouse.

### Load

The transformed data is loaded into the PostgreSQL warehouse.

Dimension tables are populated before the fact tables to ensure that the required foreign key references exist.

The ETL implementation is available in:

```text
etl/load_retail_data.py
```

## Source Datasets

The project uses six CSV datasets containing simulated retail business information.

| Dataset | Records | Description |
|---|---:|---|
| Customers | 150 | Customer profiles, demographics, loyalty tiers, and segments |
| Products | 8 | Product categories, brands, costs, and supplier references |
| Suppliers | 3 | Supplier identification and regional information |
| Stores | 5 | Store names, locations, cities, provinces, and regions |
| Sales | 1,800 | Retail transaction information |
| Inventory | 520 | Inventory snapshots, stock quantities, reorder levels, and restocking information |

The source datasets are located in the `data/` directory.

## Visualizations

Tableau was used to create visualizations based on the retail warehouse data.

The dashboards help present information in a more accessible format, making it easier to identify patterns and understand retail performance.

The project includes the following visualizations:

### Customer Demographics and Profit

Examines profitability across customer demographics and loyalty tiers. This visualization helps identify customer groups that contribute to business profitability.

### Profit and Discounts by Location

Compares profit and discount amounts across retail locations. This visualization helps evaluate differences in store performance and discount activity.

### Restocking and Inventory by Location

Displays inventory quantities and restocking activity across different stores. This visualization helps monitor stock availability and compare inventory management between locations.

Dashboard screenshots are included in the `dashboards/` directory.

The Tableau workbook is located in:

```text
data/class activity.twb
```

It can be opened using Tableau Desktop. Depending on the local environment, its data connections may need to be reconfigured.

## Cloud Deployment and Loading

The proposed cloud deployment uses **NeonDB**, a serverless PostgreSQL platform.

The PostgreSQL warehouse schema and tables can be hosted on NeonDB, allowing authorized team members to access the database remotely without maintaining a locally hosted database server.

The existing PostgreSQL schema and Python ETL script can be used with NeonDB because the ETL process uses a PostgreSQL connection through the `DATABASE_URL` environment variable.

### Cloud Deployment Steps

1. Create a PostgreSQL project using NeonDB.
2. Create or select a database for the retail warehouse.
3. Retrieve the database connection details from the NeonDB dashboard.
4. Configure the `DATABASE_URL` environment variable using the cloud database connection details.
5. Connect to the cloud database through pgAdmin or another PostgreSQL client.
6. Execute `sql/retail_warehouse_schema.sql` against the cloud database to create the warehouse tables.
7. Configure the ETL script to use the cloud database connection.
8. Run the ETL script:

```bash
python etl/load_retail_data.py
```

9. Verify that the dimension and fact tables contain the expected records.
10. Connect Tableau to the cloud PostgreSQL database to access the warehouse for visualization.

This approach allows the same warehouse schema and ETL implementation to operate against either a local PostgreSQL server or a cloud-hosted PostgreSQL database.

**Note:** NeonDB is the proposed deployment environment. The deployment steps describe how the existing warehouse could be hosted in the cloud.

## Security Considerations

The proposed deployment includes several security measures:

- **Access Control:** Database permissions would be assigned according to user roles and responsibilities, ensuring that only authorized users can access the warehouse.
- **Encryption in Transit:** Database connections would use SSL/TLS encryption to protect information during transmission.
- **Encryption at Rest:** Stored database information would be protected through storage encryption.
- **Backups:** Regular backups would help protect against accidental deletion, data loss, and system failures.
- **Credential Protection:** Database passwords and connection strings must be supplied through environment variables and must never be committed to GitHub.

## Repository Contents

The repository contains the following project resources:

```text
advdb-activity4-4/
│
├── dashboards/
│   └── Dashboard screenshots
│
├── data/
│   ├── customers.csv
│   ├── inventory.csv
│   ├── products.csv
│   ├── sales.csv
│   ├── stores.csv
│   ├── suppliers.csv
│   └── class activity.twb
│
├── etl/
│   └── load_retail_data.py
│
├── report/
│   └── Technical report PDF
│
├── sql/
│   └── retail_warehouse_schema.sql
│
├── README.md
└── Table relationships.png
```

## Team Contributions

| Team Member | Contribution |
|---|---|
| Saihaj Mann | Tableau visualization and dashboard development |
| Vivek Patel | Data warehouse schema design and ETL |
| Nathan Woyessa | GitHub repository creation and organization |
| Kyle Ince | Documentation and technical report |

## AI Disclosure

ChatGPT (OpenAI) was used exclusively to assist with drafting and organizing the README.md documentation. The information was based on the group's existing project files and technical report.

The database schema, ETL implementation, datasets, Tableau visualizations, and business analysis were completed by the group members. AI assistance was limited to README documentation.

---

**Course:** DBAD-4000-BSA – Advanced Database  
**Institution:** Southern Alberta Institute of Technology (SAIT)  
**Semester:** Fall 2026  
**Group:** 4