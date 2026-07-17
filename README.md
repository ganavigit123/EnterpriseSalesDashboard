# 📊 Enterprise Sales & Promotion Analytics Center

[![Python Version](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)](https://www.python.org/)
[![Database](https://img.shields.io/badge/Database-PostgreSQL%20%7C%20SQL%20Server-4169E1?style=flat&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Framework](https://img.shields.io/badge/Framework-Dash%20%7C%20Plotly-0052FF?style=flat&logo=dash&logoColor=white)](https://dash.plotly.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg?style=flat)](https://opensource.org/licenses/MIT)

An enterprise-grade, high-performance Business Intelligence and Analytics platform designed for modern retail frameworks. The application simulates, processes, and visualizes over **100,000+ granular sales ledger transactions**, **50,000 inventory data links**, **500 unique SKU line definitions**, and **100 physical retail hubs**.

Equipped with a comprehensive relational database backbone and an interactive **20-chart dashboard control room**, this project bridges high-velocity data pipelines with automated operational insights.

---

# 🗺️ System Topology Architecture

The application implements a decoupled, modern multi-tier analytics pattern optimized for low database strain and sub-second UI rendering latency:

```text
+-----------------------------------------------------------------+
|                        PRESENTATION TIER                        |
|  [ Dash UI Workspace ] <---> [ Responsive Grid Palette Layout ] |
+--------------------------------+--------------------------------+
                                 |
                      (Asynchronous Event State)
                                 |
                                 v
+-----------------------------------------------------------------+
|                    ANALYTICAL TRANSFORMATION                    |
|  [ Pandas Vector Slicing ] <---> [ NumPy Mathematical Routing ] |
+--------------------------------+--------------------------------+
                                 |
                   (SQLAlchemy Connection Pool)
                                 |
                                 v
+-----------------------------------------------------------------+
|                        PERSISTENCE TIER                         |
|  [ Optimized Index B-Trees ] <---> [ Aggregation Data Cubes ]   |
+-----------------------------------------------------------------+
```

---

# 🎨 Dashboard Workspace Gallery

## 🪐 Strategic Revenue Matrix (Overview)

*Place your screenshot demonstrating core multi-level timelines, choropleth territorial maps, and financial indicators here.*

![Strategic Revenue Workstation](assets/overview_dashboard.png)

---

## 📈 Segment Densities & Hierarchical Breakdown

*Place your screenshot showcasing the treemap hierarchy splits, zonal distribution bar charts, and category sunburst partitions here.*

![Hierarchical Analysis Engine](assets/hierarchical_breakdown.png)

---

# ⚙️ Enterprise Configuration Manifest

The workspace is highly modular and strictly structured to enforce clear separation of concerns:

```text
EnterpriseSalesDashboard/
│
├── app.py                      # Production WSGI server context configuration
├── config.py                   # Global system constants & corporate dark/light palettes
├── requirements.txt            # System dependencies manifest
├── README.md                   # Operational playbook guide
├── .env                        # Private environment parameters configuration
│
├── database/
│   ├── connection.py           # Thread-safe SQLAlchemy pooled lifecycle wrapper
│   └── seed_database.py        # 100k data record simulation & ingestion pipeline
│
├── sql/
│   ├── create_tables.sql       # DDL relational entity schemas & B-Tree indexes
│   ├── views.sql               # Automated analytical data cube views
│   ├── procedures.sql          # Stored campaign incremental lift procedures
│   └── analytics_queries.sql   # Advanced MoM trend window queries
│
├── dashboard/
│   ├── layout.py               # Front-end structural grid configurations
│   ├── callbacks.py            # Central state router and cross-filtering engine
│   ├── charts.py               # 20-chart Plotly Express visual asset factory
│   ├── filters.py              # Interactive dropdown slice elements
│   ├── cards.py                # Reusable KPI component generators
│   └── styles.py               # Dark/Light CSS container style blueprints
│
└── utils/
    ├── helpers.py              # Database memory extraction interface pipelines
    ├── calculations.py         # Advanced business metrics formulas (Lift, Turnover)
    └── constants.py            # Global dashboard title constraints
```

---

# 🚀 Stand-up & Deployment Manual

## 1. Configure System Core Variables

Install the required dependencies.

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root.

```ini
DB_ENGINE=postgresql
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sales_analytics_db
DB_USER=postgres
DB_PASSWORD=your_secure_adminpass

APP_HOST=0.0.0.0
APP_PORT=8050
DEBUG_MODE=True
```

---

## 2. Trigger Data Ingestion and Architecture Compilation

Execute the synthetic data seed engine. This automatically checks the database, creates all tables, generates **100,000+ transaction records**, and builds the analytical views.

```bash
python database/seed_database.py
```

---

## 3. Boot Up the Dashboard Server

Launch the dashboard application.

```bash
python app.py
```

The application will be available at:

```
http://localhost:8050
```

---

# 📊 Key Features

- 📈 Interactive Business Intelligence Dashboard
- 📦 Inventory Analytics
- 💰 Revenue & Profit Analysis
- 🛍️ Product Category Performance
- 🌍 Regional Sales Monitoring
- 📅 Monthly & Yearly Trend Analysis
- 🎯 Promotion Effectiveness Tracking
- 📉 KPI Summary Cards
- 📊 20+ Interactive Plotly Visualizations
- ⚡ High-performance SQLAlchemy Connection Pooling
- 🔄 Dynamic Cross-filtering
- 📌 Responsive Dashboard Layout

---

# 🛠️ Technology Stack

| Layer | Technology |
|-------|------------|
| Programming Language | Python 3.12 |
| Dashboard | Dash |
| Visualization | Plotly Express |
| Data Processing | Pandas, NumPy |
| Database | PostgreSQL / SQL Server |
| ORM | SQLAlchemy |
| Environment | python-dotenv |
| Deployment | WSGI Compatible |

---

# 📂 Database Scale

| Component | Volume |
|----------|--------|
| Sales Transactions | 100,000+ |
| Inventory Records | 50,000+ |
| Products (SKU) | 500+ |
| Retail Stores | 100 |
| Dashboard Charts | 20+ |

---

# 📄 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

Developed as an enterprise-grade Business Intelligence dashboard demonstrating modern analytics architecture, scalable database design, and interactive visualization using Python, Dash, Plotly, and SQLAlchemy.