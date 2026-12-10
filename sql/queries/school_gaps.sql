/* SCHOOL GAPS
For each student row, find the teacher row at the same school for the same
question, then put them side by side
 */

SELECT
    s.dbn,
    s.question,
    q.label,
    ROUND(s.pct_positive, 3)                    AS student_pct,
    ROUND(t.pct_positive, 3)                    AS teacher_pct,
    ROUND(t.pct_positive - s.pct_positive, 3)   AS gap
FROM responses AS s
JOIN responses AS t
    ON s.dbn = t.dbn
    AND s.question = t.question
JOIN questions AS q
    ON q.question = s.question
WHERE s.respondent = 'student' 
    AND t.respondent = 'teacher' 
    AND s.n_responses >= 10
    AND t.n_responses >= 10
ORDER BY s.question, s.dbn;
