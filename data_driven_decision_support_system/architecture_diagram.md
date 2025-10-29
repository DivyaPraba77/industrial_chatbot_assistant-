# Architecture Diagram for Data-Driven Decision Support System

## Overview
The architecture diagram illustrates the integration of data from ERP, SCADA, and analytics platforms to provide actionable insights for maintenance operations.

## Diagram
```plaintext
+------------------+       +------------------+       +------------------+
|     ERP System   | <---> |   SCADA System   | <---> | Analytics Platform|
| (Resource Data)  |       | (Operational Data)|     | (Data Insights)  |
+------------------+       +------------------+       +------------------+
        |                        |                        |
        |                        |                        |
        +------------------------+------------------------+
                             |
                             |
                     +------------------+
                     |   Data Warehouse |
                     |   for Integration|
                     +------------------+
                             |
                             |
                     +------------------+
                     |   Visualization  |
                     |   Dashboards     |
                     +------------------+
```

## Key Components
- **ERP System:** Provides resource data for analysis.
- **SCADA System:** Supplies operational data for insights.
- **Analytics Platform:** Analyzes data to provide actionable insights.
- **Data Warehouse:** Consolidates data from multiple sources.
- **Visualization Dashboards:** Display insights for decision-making.