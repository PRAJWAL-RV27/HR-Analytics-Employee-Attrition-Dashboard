SELECT 
    Department,
    COUNT(*) AS total_employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS attrition_rate_pct
FROM employee_attrition
GROUP BY Department
ORDER BY attrition_rate_pct DESC;

SELECT 
    Department,
    Attrition,
    ROUND(AVG(YearsAtCompany), 1) AS avg_tenure_years,
    COUNT(*) AS employee_count
FROM employee_attrition
GROUP BY Department, Attrition
ORDER BY Department, Attrition;

SELECT 
    Department,
    ROUND(AVG(JobSatisfaction), 2) AS avg_job_satisfaction,
    ROUND(AVG(EnvironmentSatisfaction), 2) AS avg_environment_satisfaction,
    ROUND(AVG(WorkLifeBalance), 2) AS avg_worklife_balance
FROM employee_attrition
GROUP BY Department
ORDER BY avg_job_satisfaction ASC;

SELECT 
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS overall_attrition_rate_pct
FROM employee_attrition;

SELECT 
    JobRole,
    COUNT(*) AS total,
    ROUND(AVG(MonthlyIncome), 0) AS avg_income,
    ROUND(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 1) AS attrition_rate_pct
FROM employee_attrition
GROUP BY JobRole
HAVING attrition_rate_pct > (SELECT AVG(CASE WHEN Attrition = 'Yes' THEN 100.0 ELSE 0 END) FROM employee_attrition)
ORDER BY attrition_rate_pct DESC;