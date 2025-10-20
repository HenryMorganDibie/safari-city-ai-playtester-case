# 🦁 Safari City: Retention Strategy Case Study (Data-to-Decision Workflow)

## 1. Project Overview

This project demonstrates the complete product data science workflow: **Detection (Funnel) → Diagnosis (Clustering) → Solution (LLM Strategy) → Validation (A/B Test Plan).**

Using data derived from the "Safari City Early Player Journey Analysis," the goal was to eliminate a critical churn bottleneck impacting the game's Week 1 retention (baseline: 25%).

## 2. Methodology & Key Findings

### A. Root Cause Discovery (K-Means Clustering)
* **Method:** K-Means Clustering was applied to level performance metrics (Fail Rate, Avg Attempts) to move beyond generalized drop-offs and isolate the single most problematic level.
* **Finding:** The analysis isolated **Level L4** as the sole member of the "Struggle Zone" cluster, with a **75.0% Fail Rate** and **4.2 Avg Attempts.**

### B. Strategic Solution (AI Playtester)
* **Method:** An LLM was leveraged to act as a Senior Game Designer, generating a specific, measurable design fix based on the clustering data.
* **Actionable Tweak:** **Increase the starting move count for Level L4 by +2 moves.** (This targets the hypothesized resource deficit causing unfair near-miss failures).

## 3. Validation Plan

The proposed fix is designed to be validated via a 14-day A/B test.

| Metric Type | Metric Definition | Goal |
| :--- | :--- | :--- |
| **Primary Success Metric** | Level L5 Entry Rate | Increase progression from L4 to L5 by > 20% relative lift. |
| **Guardrail Metric** | Day 7 Retention (Overall) | Must remain stable or increase to prevent later churn from reduced difficulty. |

***

## 4. Execution & Code Guide

### Project Structure

<pre lang="markdown">
Safari_City_AI_Playtester/
├── 1_Data_Input/
│   └── level_performance_metrics.csv (Aggregated, self-derived data)
├── 2_Clustering_Code/
│   └── level_clustering_script.py (K-Means analysis)
└── 3_LLM_Output_and_Report/
    ├── clustered_data_for_llm.txt (Output for the LLM)
    └── AI_Level_Tuning_Report.md (Full Strategy Document)
</pre>

## ⚙️ Setup Instructions

### 1. Activate Environment  
Ensure your Python virtual environment is active.

```powershell
# (Optional, if not already active)
.\.venv\Scripts\activate
``` 

## 2. Install Dependencies: Install required libraries.
```bash

pip install pandas scikit-learn
```

## 3. Run Analysis: Execute the Python script to perform clustering and generate the LLM input file.
``` bash
python .\Safari_City_AI_Playtester\2_Clustering_Code\level_clustering_script.py
```
## 4. Full Report

For the detailed analysis, original report context, and the complete AI-Generated Design Strategy, click the link below:

➡️ **[🔥 READ THE FULL, COMPREHENSIVE CASE STUDY REPORT HERE](https://drive.google.com/file/d/1Kvo6efFYYpF1yXE9uC2XgelcAeD_78BB/view?usp=sharing)**    