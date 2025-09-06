# Deloitte Virtual Internship – Data Analytics (Forage)

This repository contains the work I completed as part of the **Deloitte Australia Virtual Internship** on [Forage](https://www.theforage.com/).  
The program simulated real client projects, focusing on **data analytics, visualization, and business insights** for a multinational client, **Daikibo Industrials**.

---

## 📊 Project 1: Telemetry Data Analysis

- **Objective:** Identify which factory and which machine type had the highest downtime.  
- **Data:** JSON telemetry logs from 4 factories across Japan, Germany, and China.  
- **Tools:** Python (preprocessing), Tableau (visualization).  
- **Method:**
  - Normalized JSON telemetry data.
  - Created a calculated field `Unhealthy = 10` for each unhealthy status (10 mins downtime).
  - Built dashboards:
    - **Downtime per Factory**
    - **Downtime per Device Type** (filterable by factory)
- **Key Insight:**  
  - **Daikibo Factory Seiko (Osaka, Japan)** had the most downtime (480 mins).  
  - The **LaserWelder** machines accounted for nearly all of this downtime.

---

## 📊 Project 2: Gender Pay Equality Analysis

- **Objective:** Quantify and classify gender pay equality across factories and job roles.  
- **Data:** Excel table with Equality Scores (-100 to +100).  
- **Tools:** Excel.  
- **Method:**
  - Created a new column `Equality class` with rules:
    - `Fair` → score between -10 and +10  
    - `Unfair` → score between -20 to -11 or 11 to 20  
    - `Highly Discriminative` → score ≤ -21 or ≥ 21  
- **Key Insight:**  
  - Identified roles with **highly discriminative pay gaps**, helping HR focus on priority problem areas.  

---

## 🛠️ Skills Demonstrated
- Data preprocessing (Python, JSON handling)  
- Data visualization & dashboards (Tableau)  
- Business analysis & storytelling  
- HR equality analysis (Excel)  

---

## 📂 Repository Contents
- `Task_5_Equality_Table_Updated.xlsx` → Final processed HR equality dataset with classifications  
- `Task_5_Equality_Table_Final.zip` → Packaged version of the Excel file for easy download  
- Tableau Dashboard Screenshot → Visualization of factory downtime  

---

## 🎓 Certification
This project was completed as part of the **Deloitte Australia Virtual Internship on Forage**, and I earned a certificate of completion.  
