/* GAPS BY QUESTION
One row per question
*/

SELECT 
    question,
    label,
    COUNT(*)                    AS n_schools,
    ROUND(AVG(student_pct), 3)  AS avg_student_pct,
    ROUND(AVG(teacher_pct), 3)  AS avg_teacher_pct, 
    ROUND(AVG(gap), 3)          AS avg_gap
FROM school_gaps_v
GROUP BY question, label
ORDER BY avg_gap DESC;
