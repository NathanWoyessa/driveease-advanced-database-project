# Class Activity 4: Transforming Data into Insights

## Project Overview

This project focuses on transforming retail data into meaningful insights through the design of a PostgreSQL data warehouse and the creation of interactive visualizations using Tableau.

The data warehouse follows a **star schema** to organize retail sales and inventory information. This structure allows data to be analyzed across multiple dimensions, including customers, products, stores, suppliers, and dates.

The project demonstrates how structured data can be used to support retail analytics, inventory monitoring, and business decision-making.

## Technologies Used

- **PostgreSQL 18:** Database management and data warehouse implementation.
- **Tableau:** Data visualization and dashboard development.
- **NeonDB:** Proposed cloud-hosted PostgreSQL deployment environment.
- **GitHub:** Project version control and collaboration.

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

## Visualizations

Tableau was used to create visualizations based on the retail warehouse data.

The dashboards help present information in a more accessible format, making it easier to identify patterns and understand retail performance.

Dashboard screenshots are included in this repository.

## Cloud Deployment

The proposed cloud deployment uses **NeonDB**, a serverless PostgreSQL platform.

The PostgreSQL warehouse schema and tables could be hosted on NeonDB, allowing authorized team members to access the database remotely without maintaining a locally hosted database server.

ETL scripts and other database operations could connect to the hosted database through a PostgreSQL connection string.

## Security Considerations

The proposed deployment includes several security measures:

- **Access Control:** Database permissions would be assigned according to user roles and responsibilities.
- **Encryption in Transit:** Database connections would use encrypted connections to protect information during transmission.
- **Encryption at Rest:** Stored database information would be protected through storage encryption.
- **Backups:** Regular backups would help protect against accidental deletion, data loss, and system failures.

## Repository Contents

The repository contains the PostgreSQL warehouse schema, supporting project data, Tableau visualization files, dashboard screenshots, and the technical report.

Refer to the included files for the database implementation, visualization work, and project documentation.

## Team Contributions

| Team Member | Contribution |
|---|---|
| Saihaj Mann | Tableau visualization and dashboard development |
| Vivek Patel | Data warehouse schema design and ETL |
| Nathan Woyessa | GitHub repository creation and organization |
| Kyle Ince | Documentation and technical report |

## AI Disclosure

AI assistance was used to help structure and organize this README file. The project implementation, database work, visualizations, and technical report are the work of the project team.