# DataSense AI Agent

## A Multi-Agent Reasoning System for Intelligent Dataset Analysis and Automated Insight Generation

---

## Problem Statement

Organizations, students, and businesses generate large volumes of data every day. However, extracting meaningful insights from datasets requires technical expertise, time, and specialized analytical tools.

Many users struggle to:

* Understand dataset quality
* Detect missing or duplicate data
* Identify trends and anomalies
* Generate business insights
* Create reports for decision-making

There is a need for an intelligent system that can automate these tasks and provide actionable recommendations.

---

## Solution

DataSense AI Agent is a Multi-Agent Reasoning Platform inspired by Microsoft AI Foundry principles.

The platform allows users to upload datasets and automatically receive:

* Data quality assessments
* Trend analysis
* Anomaly detection
* Business insights
* Recommendations
* Downloadable PDF reports

The system uses multiple specialized agents that collaborate to analyze datasets and support intelligent decision-making.

---

### Architecture Diagram

<p align="center">
  <img src="img.png" style="width: 30%;" />
</p>

---

## Agents

### 1. Data Understanding Agent

Responsibilities:

* Analyze dataset structure
* Count rows and columns
* Detect missing values
* Detect duplicate records
* Evaluate data quality

---

### 2. Reasoning Agent

Performs a seven-step reasoning workflow:

1. Understand Dataset
2. Validate Data Quality
3. Identify Key Variables
4. Detect Trends
5. Detect Anomalies
6. Generate Insights
7. Recommend Actions

---

### 3. Business Insight Agent

Responsibilities:

* Generate business observations
* Identify opportunities
* Highlight important findings
* Suggest analytics use cases

---

### 4. Recommendation Agent

Responsibilities:

* Recommend data cleaning
* Recommend forecasting models
* Recommend customer segmentation
* Recommend dashboard creation

---

### 5. Report Generation Agent

Responsibilities:

* Generate PDF reports
* Summarize findings
* Provide downloadable results

---

## Features

### Dataset Analysis

* Upload CSV datasets
* Dataset preview
* Dataset summary
* Missing value detection
* Duplicate detection
* Dataset health score

### Visualization

* Interactive histogram charts
* Numeric column analysis
* Correlation analysis

### Multi-Agent Reasoning

* Data Understanding Agent
* Reasoning Agent
* Business Insight Agent
* Recommendation Agent
* Report Generation Agent

### Ask My Data

* Query dataset information
* Retrieve dataset statistics
* Analyze data quality metrics

### Reporting

* Generate PDF reports
* Download analysis results

---

## Tech Stack

### Frontend

* Streamlit

### Backend

* Python 3.10

### Data Processing

* Pandas
* NumPy

### Visualization

* Plotly

### Reporting

* ReportLab

### Version Control

* Git
* GitHub

### Future Integration

* Azure AI Foundry
* Azure OpenAI
* Microsoft 365 Copilot

---

## Microsoft AI Foundry Alignment

DataSense AI Agent follows a multi-agent architecture inspired by Microsoft AI Foundry.

The platform demonstrates how multiple specialized agents can collaborate to:

* Understand datasets
* Perform reasoning
* Generate insights
* Recommend actions
* Produce reports

Future versions will integrate:

* Azure AI Foundry Agent Services
* Azure OpenAI Models
* Agent Orchestration
* Enterprise Connectors

---

## Microsoft 365 Copilot Alignment

The solution can be integrated into Microsoft 365 Copilot to help users:

* Analyze Excel datasets
* Generate reports
* Answer business questions
* Produce insights
* Recommend actions

Potential use cases include:

* Business Intelligence
* Financial Analytics
* Sales Analysis
* Data Quality Monitoring
* Decision Support Systems

---

## Installation

### Clone Repository

```bash
git clone https://github.com/Purushothaman-Swamynathan/DataSense-AI-Agent.git
cd DataSense-AI-Agent
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## Usage

### Step 1

Launch the application.

### Step 2

Upload a CSV dataset.

### Step 3

Review:

* Dataset Preview
* Summary Statistics
* Missing Values
* Charts
* Correlation Analysis

### Step 4

Explore the Multi-Step Reasoning Workflow.

### Step 5

Use the Ask My Data module.

### Step 6

Generate and download the PDF report.

---

## Screenshots

### Dashboard

![Dashboard](images/dashboard.png)

### Dataset Analysis

![Dataset Analysis](images/dataset.png)

### Visualization

![Visualization](images/chart.png)

### Reasoning Workflow

![Reasoning Workflow](images/reasoning.png)

### PDF Report

![PDF Report](images/report.png)

---

## Demo Workflow

1. Upload Dataset
2. Analyze Dataset Structure
3. Detect Data Quality Issues
4. Execute Reasoning Workflow
5. Generate Business Insights
6. Generate Recommendations
7. Ask Questions
8. Download PDF Report

---

## Future Scope

### Azure AI Foundry Integration

Integrate Azure AI Foundry Agent Services for enterprise-grade agent orchestration.

### Natural Language Analytics

Enable advanced conversational analytics.

### Predictive Analytics

Recommend machine learning models and forecast future trends.

### Automated Dashboard Generation

Generate complete dashboards automatically.

### Multi-Agent Collaboration

Allow specialized agents to collaborate dynamically.

### Enterprise Deployment

Support authentication, role management, and cloud deployment.

---

## Author

Purushothaman S

M.E. Big Data Analytics

Microsoft Agents League Hackathon 2026 Submission
