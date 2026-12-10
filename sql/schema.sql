/* 
sql/schema.sql
Builds the databse and creates tables for `responses`, `schools`, and `questions`.
*/

DROP TABLE IF EXISTS responses;
DROP TABLE IF EXISTS schools;
DROP TABLE IF EXISTS questions;
DROP VIEW IF EXISTS school_gaps_v;

CREATE TABLE schools (
    dbn             TEXT PRIMARY KEY,
    school_name     TEXT NOT NULL,
    enrollment      INTEGER NOT NULL,
    size_group      TEXT NOT NULL CHECK (size_group IN ('small', 'medium', 'large'))
);

CREATE TABLE questions (
    question        TEXT PRIMARY KEY,
    label           TEXT,
    student_code    TEXT,
    student_text    TEXT,
    teacher_code    TEXT,
    teacher_text    TEXT
);

/* No foreign key on dbn: one surveyed school (15K418) has no enrollment row
in the schools table, so would be left out of the comparison, when they do have
student-teacher comparison responses. Likely a new school, as no data exists for
prior years.
Size analysis will use an INNER JOIN which will exclude it. */
CREATE TABLE responses (
    dbn             TEXT NOT NULL,
    respondent      TEXT NOT NULL CHECK (respondent IN ('student', 'teacher')),
    question        TEXT NOT NULL,
    n_responses     INT NOT NULL,
    pct_positive    REAL NOT NULL CHECK (pct_positive BETWEEN 0 AND 1),
    PRIMARY KEY (dbn, respondent, question),
    FOREIGN KEY (question) REFERENCES questions(question)
);

/* SCHOOL GAPS VIEW
For each student row, find the teacher row at the same school for the same
question, then put them side by side.
Used by gaps_by_question.sql query
 */
CREATE VIEW school_gaps_v AS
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
;
