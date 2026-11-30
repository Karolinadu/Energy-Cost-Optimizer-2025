# Energy Cost Optimizer | 2025

### Electricity Market Analysis & Industrial Energy Cost Optimization

An end-to-end data analytics project focused on electricity market analysis, industrial energy consumption and cost optimization using real Polish day-ahead electricity market data, Python and Power BI.

## 1. Project Overview

Electricity price volatility creates both financial risks and optimization opportunities for industrial consumers.

The objective of this project is to evaluate how adjusting electricity consumption to market price fluctuations can reduce energy procurement costs without reducing total energy consumption.

The analysis combines historical electricity market prices with a simulated industrial consumption profile to identify cost-saving opportunities through production scheduling and demand-side flexibility.

## 2. Key Results

| Key Performance Indicator | Result |
|---|---:|
| Annual electricity consumption | 2,128.80 MWh |
| Average market electricity price | 442.06 PLN/MWh |
| Baseline unit energy cost | 471.51 PLN/MWh |
| Baseline annual energy cost | 1,003,748 PLN |
| Optimized annual energy cost | 958,722 PLN |
| Potential annual savings | 45,025.57 PLN |
| Annual cost reduction | 4.49% |
| Assumed production flexibility | 20% |
| Highest monthly cost reduction | 9.2% |
| Most favorable average price window | 10:00–14:00 |
| Share of negative price intervals | 3.55% |
| Minimum electricity price | -567.92 PLN/MWh |
| Maximum electricity price | 2,171.68 PLN/MWh |

Under the assumed production flexibility scenario, the simulated industrial consumer could potentially reduce annual electricity procurement costs by approximately PLN 45,000.

## 3. Business Objectives

The project addresses the following business questions:

- How do electricity prices vary throughout the day, month and year?
- Which hours offer the most favorable electricity purchasing conditions?
- How does an industrial consumption profile affect total energy procurement costs?
- What savings can be achieved by shifting electricity consumption to lower-priced periods?
- How does production flexibility influence potential financial savings?
- When do negative electricity prices occur most frequently?
- How can market data support industrial energy management decisions?

## 4. Data Sources

### Electricity Market Data

- Source: Polskie Sieci Elektroenergetyczne (PSE)
- Market: Polish Day-Ahead Electricity Market
- Analysis period: January–December 2025
- Currency: PLN
- Electricity price unit: PLN/MWh

PSE API endpoint:

https://api.raporty.pse.pl/api/csdac-pln

PSE data portal:

https://raporty.pse.pl/

### Industrial Energy Consumption

The industrial electricity consumption profile was synthetically generated for analytical and simulation purposes.

The model represents a hypothetical industrial facility with:

- Higher electricity consumption during production hours.
- Lower electricity consumption outside production hours.
- Partial flexibility in the scheduling of energy-intensive processes.
- Constant total energy consumption before and after optimization.

The project uses real historical electricity prices but does not contain actual industrial customer consumption data.

## 5. Technologies and Tools

| Technology | Application |
|---|---|
| Python | Data processing, analysis and optimization |
| Pandas | Data transformation and aggregation |
| NumPy | Numerical calculations and simulation |
| Matplotlib | Exploratory data visualization |
| Power BI | Interactive dashboards and business reporting |
| DAX | Business metrics and analytical measures |
| Power Query | Data preparation and transformation |
| PyCharm | Python development environment |
| GitHub | Version control and project documentation |

## 6. Analytical Methodology

### Stage 1 - Data Acquisition and Preparation

- Acquisition of historical electricity price data from PSE.
- Conversion of source data into an analytical dataset.
- Data type validation.
- Preparation of date and time variables.
- Verification of missing values and duplicate records.

### Stage 2 - Exploratory Data Analysis

Analysis of electricity market price behavior, including:

- Monthly and hourly average prices.
- Minimum and maximum electricity prices.
- Seasonal price fluctuations.
- Negative electricity price intervals.
- Intraday price patterns.
- Identification of favorable energy procurement periods.

### Stage 3 - Industrial Consumption Simulation

Development of a synthetic industrial electricity consumption profile representing production and non-production hours.

The simulated consumption profile was combined with historical electricity prices to calculate baseline electricity procurement costs.

### Stage 4 - Energy Cost Optimization

The optimization scenario assumes that a portion of industrial electricity consumption can be shifted between time periods.

The model reallocates flexible electricity consumption towards lower-priced periods while maintaining total electricity consumption.

The baseline scenario is compared with an optimized scenario assuming 20% production flexibility.

### Stage 5 - Financial Analysis

The financial assessment includes:

- Baseline electricity procurement costs.
- Optimized electricity procurement costs.
- Annual and monthly financial savings.
- Percentage cost reduction.
- Consumption-weighted electricity prices.
- Identification of months with the highest savings potential.

### Stage 6 - Sensitivity Analysis

Additional scenarios were analyzed to evaluate the relationship between production flexibility and potential electricity cost savings.

The purpose of this analysis is to demonstrate how different levels of operational flexibility may influence financial performance.

### Stage 7 - Business Intelligence Reporting

The analytical results were presented in a four-page Power BI report designed to support business interpretation and decision-making.

## 7. Power BI Dashboard

The report consists of four analytical pages.

### 7.1 Executive Summary

A high-level overview of the project's financial and operational results.

The dashboard presents key performance indicators and summarizes the potential benefits of electricity consumption optimization.

### 7.2 Energy Cost Analysis

Analysis of industrial electricity procurement costs and consumption patterns.

Key visualizations include:

- Monthly baseline and optimized electricity costs.
- Average monthly electricity prices.
- Monthly electricity consumption.
- Average market electricity price.
- Consumption-weighted unit energy cost.

### 7.3 Energy Optimization Analysis

Analysis of demand-side flexibility and potential cost reduction.

Key visualizations include:

- Baseline and optimized daily consumption profiles.
- Average electricity prices by hour.
- Monthly percentage cost reduction.
- Potential annual financial savings.
- Business recommendations.

### 7.4 Market Price Analysis

Detailed analysis of electricity price volatility and market behavior.

Key visualizations include:

- Electricity price heatmap by month and hour.
- Monthly occurrence of negative electricity prices.
- Monthly minimum, average and maximum electricity prices.
- Market price indicators.
- Business recommendations based on observed market patterns.

The Power BI report and its PDF version are available in the [dashboard](dashboard/) directory.

Dashboard previews are available in the [images](images/) directory.

## 8. Key Business Insights

### Energy Cost Reduction

The modeled 20% production flexibility scenario resulted in potential annual savings of PLN 45,025.57, corresponding to a 4.49% reduction in electricity procurement costs.

This demonstrates the potential financial value of aligning industrial electricity consumption with market price fluctuations.

### Optimal Consumption Periods

The analysis identified the period between 10:00 and 14:00 as a favorable average price window.

Shifting selected energy-intensive processes towards these hours may reduce electricity procurement costs, subject to operational and technological constraints.

### Seasonal Optimization Potential

The highest monthly cost reduction was observed in June:

- Monthly cost reduction: 9.2%.
- Potential monthly savings: PLN 5,551.08.

The results indicate that optimization opportunities vary significantly throughout the year.

### Negative Electricity Prices

Negative electricity prices accounted for 3.55% of the analyzed market price intervals.

The highest concentration of negative price intervals was observed during spring and early summer.

Approximately 63.1% of all negative price intervals occurred between April and June.

### Electricity Price Volatility

Historical electricity prices ranged from -567.92 PLN/MWh to 2,171.68 PLN/MWh.

This significant price variation highlights the potential importance of flexible consumption management and market-based energy procurement strategies.

## 9. Business Recommendations

Based on the analytical results, industrial electricity consumers could consider:

- Adjusting production schedules to electricity market price fluctuations.
- Shifting flexible energy-intensive processes towards lower-priced periods.
- Monitoring day-ahead electricity market prices.
- Evaluating the potential benefits of dynamic or market-indexed electricity procurement contracts.
- Assessing operational flexibility and technological limitations.
- Evaluating battery energy storage systems (BESS) as a potential complementary solution.
- Developing automated energy cost monitoring and forecasting tools.

These recommendations should be validated using actual industrial consumption data, contractual conditions and operational constraints before implementation.

## 10. Repository Structure

    Energy-Cost-Optimizer-2025/
    |
    |-- dashboard/
    |   Power BI report and PDF version
    |
    |-- data/
    |   Source data and analytical results
    |
    |-- images/
    |   Power BI dashboard previews
    |
    |-- scripts/
    |   Python analytical scripts
    |
    |-- README.md

### Python Scripts

| Script | Description |
|---|---|
| Energy_cost_optimization.py | Initial data processing |
| 02_data_quality.py | Data quality verification |
| 03_EDA_price_analysis.py | Exploratory electricity price analysis |
| 04_consumption_profile.py | Industrial consumption simulation |
| 05_energy_optimization.py | Energy consumption optimization |
| 06_savings_analysis.py | Financial savings analysis |
| 07_daily_profile.py | Daily consumption profile analysis |
| 08_sensitivity_analysis.py | Production flexibility sensitivity analysis |

## 11. How to Run the Project

Clone the repository:

    git clone https://github.com/Karolinadu/Energy-Cost-Optimizer-2025.git

Install the required Python libraries:

    pip install pandas numpy matplotlib

Review the input and output file paths in the Python scripts before execution.

Run the scripts in analytical order, starting with the initial data processing script and continuing with scripts 02–08.

To explore the interactive dashboard, open the PBIX file located in the dashboard directory using Power BI Desktop.

If necessary, update the data source paths in Power BI to point to the local CSV files.

A PDF version of the report is also provided for users without Power BI Desktop.

## 12. Assumptions and Limitations

- Electricity prices are based on historical market data for 2025.
- Industrial electricity consumption is simulated.
- The optimization model assumes partial production flexibility.
- The analysis focuses on the electricity commodity cost rather than the complete electricity invoice.
- Distribution charges, taxes, contractual fees and other additional costs are not explicitly modeled.
- The model does not fully represent industrial technological and operational constraints.
- Battery energy storage investment costs and operational parameters are not included.
- Historical optimization results do not guarantee future savings.
- The results represent a retrospective analytical simulation rather than a real-time production scheduling system.

The project is intended as an analytical proof of concept and a demonstration of potential business value.

## 13. Future Development

Potential extensions of the project include:

- Integration of actual industrial electricity consumption data.
- Automated electricity price data acquisition through the PSE API.
- Electricity price forecasting using machine learning.
- Battery energy storage optimization.
- Comparison of fixed-price and market-indexed electricity contracts.
- Integration of photovoltaic generation profiles.
- Advanced production scheduling optimization.
- Automated data pipelines and cloud-based analytics.

## 14. Author

Karolina Dudek

Energy industry professional with a background in renewable energy project management, data analytics and business intelligence.

Professional interests:

- Energy market analytics
- Electricity cost optimization
- Energy management
- Data analytics
- Business intelligence
- Renewable energy and energy storage

GitHub: https://github.com/Karolinadu

---

This project was developed as an independent portfolio project combining energy industry knowledge with Python-based data analytics and Power BI reporting.
