/* GAPS BY SIZE
One row per question per size group
*/
SELECT 
    g.question,
    g.label,
    s.size_group,
    COUNT(*)                    AS n_schools,
    ROUND(AVG(g.student_pct), 3)  AS avg_student_pct,
    ROUND(AVG(g.teacher_pct), 3)  AS avg_teacher_pct, 
    ROUND(AVG(g.gap), 3)          AS avg_gap 
FROM school_gaps_v AS g
INNER JOIN schools AS s
    ON s.dbn = g.dbn
GROUP BY g.question, g.label, s.size_group
ORDER BY g.question, 
    CASE s.size_group
        WHEN 'small'    THEN 1
        WHEN 'medium'   THEN 2
        WHEN 'large'    THEN 3
    END;