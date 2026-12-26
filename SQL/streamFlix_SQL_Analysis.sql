SELECT
    COUNT(*) AS total_subscribers,
    SUM(CASE WHEN is_active THEN 1 ELSE 0 END) AS active,
    ROUND(100.0 * SUM(CASE WHEN is_active THEN 1 ELSE 0 END) / COUNT(*), 1) AS active_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN NOT is_active THEN 1 ELSE 0 END) / COUNT(*), 1) AS churn_rate_pct
FROM subscribers;

SELECT
    COUNT(*) AS total_subscribers,
    SUM(CASE WHEN is_active THEN 1 ELSE 0 END) AS active,
    ROUND(100.0 * SUM(CASE WHEN is_active THEN 1 ELSE 0 END) / COUNT(*), 1) AS active_rate_pct,
    ROUND(100.0 * SUM(CASE WHEN NOT is_active THEN 1 ELSE 0 END) / COUNT(*), 1) AS churn_rate_pct
FROM subscribers;


-- =========================================
-- STREAMFLIX FINAL SQL ANALYSIS
-- =========================================

-- Q9: Subscriber Active Rate and Churn Rate Analysis
-- Q10: Monthly Recurring Revenue and ARPU Analysis
-- Q12: Content Investment Efficiency by Genre

-- Data Import Issues:
-- watch_history.csv: Date format error during import.
-- ratings.csv: Data not imported.
-- reviews.csv: Data not imported.
-- watchlist.csv: Data not imported.

-- ==============================================
-- STREAMFLIX PROJECT: FINAL SUBMISSION NOTES
-- ==============================================

-- Successfully completed SQL analyses:
-- Q9: Subscriber Active Rate and Churn Rate
-- Q10: Monthly Recurring Revenue and ARPU
-- Q12: Content Investment Efficiency by Genre

-- Data import status:
-- titles: 388 records successfully imported.
-- subscribers: 7387 records available.
-- watch_history: Import unsuccessful due to date format issue.
-- ratings: No records imported.
-- reviews: No records imported.
-- watchlist: No records imported.

-- Q1-Q8 depend on watch_history data.
-- Q11 depends on watchlist data.
-- These queries cannot provide meaningful results
-- until the required data is imported.

-- Q9, Q10 and Q12 were executed using available data.
-- ==============================================


-- Q12: CONTENT INVESTMENT EFFICIENCY BY GENRE

SELECT
    t.primary_genre,
    ROUND(SUM(t.license_cost_usd) / 1000.0, 0)
        AS spend_thousands_usd,
    ROUND(SUM(t.total_watch_hours), 0)
        AS watch_hours,
    ROUND(
        SUM(t.total_watch_hours) /
        (SUM(t.license_cost_usd) / 1000.0), 3
    ) AS hours_per_1k_usd
FROM titles t
GROUP BY t.primary_genre
ORDER BY hours_per_1k_usd DESC;