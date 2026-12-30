# Does Bad Air Move Quick Commerce?

### An Exploratory Study of Air Pollution and Quick-Commerce Activity in India

## 1. Project Overview

This project explores the relationship between air pollution and quick-commerce activity in India.

The study examines historical PM2.5 concentrations across 10 Indian cities alongside quarterly operating indicators from major quick-commerce platforms: Blinkit, Zepto and Swiggy Instamart.

The objective was to investigate whether periods of higher air pollution coincide with changes in quick-commerce activity and to explore the potential role of seasonal patterns in consumer behaviour.

Rather than assuming a relationship exists, the project focuses on exploratory analysis, data quality and the limitations of drawing conclusions from aggregate datasets.

## 2. Research Questions

- How do PM2.5 pollution levels vary across Indian cities and seasons?
- How has quick-commerce activity evolved across major platforms?
- Do the observed pollution and quick-commerce trends provide evidence of a consistent relationship?
- What limitations prevent us from establishing a relationship between pollution and consumer demand?

## 3. Data Sources and Coverage

### Air Quality Data
- Source: XKDR Air Quality API.
- Coverage: 10 Indian cities.
- Historical period: January 2023 – September 2025.
- Main variable: Daily PM2.5 concentrations.
- Station-level observations were examined for reporting continuity and data quality.

### Weather Data
- Source: Open-Meteo.
- Daily weather observations used alongside air-quality data.

### Quick-Commerce Data
- Quarterly operating indicators for Blinkit, Zepto and Swiggy Instamart.
- Includes orders and orders per day (OPD).
- Coverage: Q1 FY24 – Q2 FY26.

## 4. Methodology

The project was conducted in three stages:

**Stage 1: Air Quality Data Audit**
- Collected and examined historical PM2.5 observations.
- Investigated missing observations and station-level reporting continuity.
- Evaluated monitoring stations based on data availability.
- Prepared daily city-level pollution datasets.

**Stage 2: Quick-Commerce Analysis**
- Examined quarterly platform-level operating indicators.
- Analysed order volumes and orders per day.
- Explored platform growth and changes over time.

**Stage 3: Combined Exploratory Analysis**
- Aggregated PM2.5 observations into quarterly city-level and overall patterns.
- Compared pollution trends with quarterly quick-commerce indicators.
- Examined seasonal variation and potential associations.
- Evaluated the limitations of combining city-level environmental data with platform-level business indicators.

## 5. Key Observations

The exploratory analysis produced three broad observations:

1. **Seasonal variation in air pollution:** PM2.5 concentrations showed substantial variation across quarters, with higher pollution levels during certain periods.

2. **Growth in quick-commerce activity:** The available platform-level indicators showed an overall increase in operating activity across the study period.

3. **No established relationship:** The combined analysis did not establish a consistent or statistically defensible relationship between air pollution and quick-commerce activity.

The observed trends alone are insufficient to determine whether pollution influences consumer behaviour or purchasing decisions.

## 6. Limitations

Several limitations affect the interpretation of this study:

- **Aggregate business data:** Quarterly platform-level indicators do not reveal city-specific demand patterns.
- **Platform growth:** Increasing platform adoption and business expansion may influence order volumes independently of environmental conditions.
- **Temporal resolution:** Quarterly aggregation may conceal shorter-term changes and seasonal relationships.
- **Station coverage:** Uneven reporting across monitoring stations introduces challenges in constructing representative city-level pollution estimates.
- **No causal identification:** The exploratory comparisons cannot establish that changes in air pollution cause changes in quick-commerce activity.

These limitations are central to interpreting the findings and avoiding unsupported conclusions.

## 7. Conclusion

This project began with the hypothesis that air pollution might influence consumer engagement with quick-commerce platforms.

The analysis established useful patterns in historical air quality and quick-commerce platform activity. However, the available data was insufficient to isolate a meaningful relationship between the two.

The study therefore remains exploratory and does not claim that higher pollution increases or decreases quick-commerce demand.

An important outcome of this project was identifying the need for more granular, city-level consumer demand data and stronger empirical methods to investigate the original research question.

## 8. Repository Structure

```text
Does-Bad-Air-Move-Quick-Commerce/
│
├── data/
│   ├── external/
│   ├── processed/
│   └── raw/
│
├── notebooks/
│   ├── 01_pollution_data_audit.ipynb
│   ├── 02_quick_commerce_data_analysis.ipynb
│   └── 03_combined_analysis.ipynb
│
├── src/
│   ├── collect_pm25.py
│   ├── collect_weather.py
│   ├── prepare_data.py
│   └── test_api.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 9. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Jupyter Notebook
- APIs and data collection
- Exploratory Data Analysis

## 10. Project Status

**Completed — Exploratory Analysis**

This repository documents the data collection, preparation and exploratory analysis conducted for the project. The findings are descriptive and should not be interpreted as evidence of causation.

---

*An independent student research project exploring the intersection of environmental conditions, consumer behaviour and quick-commerce economics.*