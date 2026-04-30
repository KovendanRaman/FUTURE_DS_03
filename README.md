# Marketing Funnel & Conversion Performance Analysis

## 📌 Project Overview
This project analyzes a bank marketing campaign to identify customer conversion stages and pinpoint lead drop-off points. The objective was to transform raw marketing data into an executive-level dashboard providing actionable insights for revenue growth and campaign efficiency.

# Marketing Funnel & Conversion Performance Analysis

![Marketing Funnel Dashboard](Dashboard_Screenshot.png)

## 📊 Live Interactive Dashboard
You can view the interactive Power BI dashboard here:  
[Live Power BI Report](https://app.powerbi.com/view?r=eyJrIjoiOWVmMzMyOTQtNzZmZS00MzVmLWE1MWItZGY5NGNiZGFlYjBmIiwidCI6IjRiMWI5MDhjLTU1ODItNDM3Ny1iYTA3LWEzNmQ2NWUzNDkzNCIsImMiOjh9)

---

## 🎯 Objectives
- **Build a multi-stage marketing funnel** (Contacted → Engaged → Converted) to track lead progression.
- **Identify high-performing demographics** and communication channels to optimize outreach.
- **Analyze seasonal trends** to determine the best timing for future campaigns.
- **Provide data-driven recommendations** to minimize lead drop-off and maximize ROI.

---

## 📊 The Dataset
- **Source:** [UCI Machine Learning Repository - Bank Marketing Dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing)
- **Description:** Data related to direct marketing campaigns (phone calls) of a Portuguese banking institution.
- **Size:** 45,211 instances with 16 features (Age, Job, Education, Balance, etc.).

---

## 🛠️ Tech Stack
- **Python:** Data fetching via `ucimlrepo` and initial data engineering.
- **Pandas:** Data manipulation and funnel stage flag creation.
- **Power BI:** Data visualization, DAX measures, and interactive reporting.
- **Power Query:** Data cleaning and chronological month sorting.

---

## 📈 Key Insights & Recommendations
🔍 Insights
The Conversion Bottleneck: While the initial engagement rate is high (89.46%), the final conversion rate is only 13.08%.
High-Value Segments: Students and retired individuals show the highest receptivity and conversion potential compared to other demographics.
Optimal Channel: Cellular outreach significantly outperforms other methods in the final conversion stage.
🚀 Strategic Recommendations
Closing Training: Focus on objection handling and closing techniques to improve the conversion-from-engagement rate.
Budget Reallocation: Prioritize student and retired demographics to maximize marketing efficiency.
Mobile-First Strategy: Prioritize cellular contact methods to increase overall funnel efficiency.

## 🧹 Data Preparation (Python)
Engineered specific stage flags to facilitate the funnel visualization and identify conversion bottlenecks.

```python
# Stage engineering logic
df['Stage_1_Contacted'] = 1
df['Stage_2_Engaged'] = df['duration'].apply(lambda x: 1 if x > 60 else 0)
df['Stage_3_Converted'] = df['y'].apply(lambda val: 1 if val == 'yes' else 0)