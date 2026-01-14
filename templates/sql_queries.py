import sqlite3
import pandas as pd

conn = sqlite3.connect('data/covid_analysis.db')
cursor = conn.cursor()

# ============================================================
# QUERY 1: Cases by State (Basic GROUP BY)
# ============================================================
print("=== Cases by State (Top 10) ===")
cursor.execute("""
    SELECT res_state, COUNT(*) as case_count
    FROM cases
    GROUP BY res_state
    ORDER BY case_count DESC
    LIMIT 10
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} cases")

# ============================================================
# QUERY 2: Cases by Month (Time Trend)
# ============================================================
print("\n=== Cases by Month ===")
cursor.execute("""
    SELECT case_month, COUNT(*) as case_count
    FROM cases
    GROUP BY case_month
    ORDER BY case_month
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} cases")

# ============================================================
# QUERY 3: Hospitalization Rate by Age Group
# ============================================================
print("\n=== Hospitalization Rate by Age Group ===")
cursor.execute("""
    SELECT 
        age_group,
        COUNT(*) as total_cases,
        SUM(CASE WHEN hosp_yn = 'Yes' THEN 1 ELSE 0 END) as hospitalized,
        ROUND(100.0 * SUM(CASE WHEN hosp_yn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 1) as hosp_rate
    FROM cases
    WHERE age_group != 'NA'
    GROUP BY age_group
    ORDER BY hosp_rate DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[3]}% hospitalized ({row[2]}/{row[1]})")

# ============================================================
# QUERY 4: Death Rate by Age Group  
# ============================================================
print("\n=== Death Rate by Age Group ===")
cursor.execute("""
    SELECT 
        age_group,
        COUNT(*) as total,
        SUM(CASE WHEN death_yn = 'Yes' THEN 1 ELSE 0 END) as deaths,
        ROUND(100.0 * SUM(CASE WHEN death_yn = 'Yes' THEN 1 ELSE 0 END) / COUNT(*), 2) as death_rate
    FROM cases
    WHERE age_group != 'NA'
    GROUP BY age_group
    ORDER BY death_rate DESC
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[3]}% death rate ({row[2]}/{row[1]})")

# ============================================================
# QUERY 5: Window Function - Rank States by Cases
# ============================================================
print("\n=== State Rankings (Window Function) ===")
cursor.execute("""
    SELECT 
        res_state,
        case_count,
        RANK() OVER (ORDER BY case_count DESC) as rank
    FROM (
        SELECT res_state, COUNT(*) as case_count
        FROM cases
        GROUP BY res_state
    )
    LIMIT 10
""")
for row in cursor.fetchall():
    print(f"  #{row[2]} {row[0]}: {row[1]} cases")

# ============================================================
# QUERY 6: Cases by Sex
# ============================================================
print("\n=== Cases by Sex ===")
cursor.execute("""
    SELECT 
        sex,
        COUNT(*) as count,
        ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM cases), 1) as percentage
    FROM cases
    WHERE sex IN ('Male', 'Female')
    GROUP BY sex
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} ({row[2]}%)")

# ============================================================
# QUERY 7: Monthly Trend with Running Total (Window Function)
# ============================================================
print("\n=== Monthly Cases with Running Total ===")
cursor.execute("""
    SELECT 
        case_month,
        monthly_cases,
        SUM(monthly_cases) OVER (ORDER BY case_month) as running_total
    FROM (
        SELECT case_month, COUNT(*) as monthly_cases
        FROM cases
        GROUP BY case_month
    )
    ORDER BY case_month
    LIMIT 12
""")
for row in cursor.fetchall():
    print(f"  {row[0]}: {row[1]} cases (cumulative: {row[2]})")

# ============================================================
# SUMMARY STATISTICS
# ============================================================
print("\n=== Summary Statistics ===")
cursor.execute("SELECT COUNT(*) FROM cases")
total = cursor.fetchone()[0]

cursor.execute("SELECT COUNT(DISTINCT res_state) FROM cases")
states = cursor.fetchone()[0]

cursor.execute("SELECT MIN(case_month), MAX(case_month) FROM cases")
date_range = cursor.fetchone()

print(f"  Total cases: {total}")
print(f"  States covered: {states}")
print(f"  Date range: {date_range[0]} to {date_range[1]}")

conn.close()

print("\n[DONE] SQL Queries Complete!")
