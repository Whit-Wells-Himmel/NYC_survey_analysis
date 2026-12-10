/* 
sql/schema.sql
Builds the databse and creates tables for `responses`, `schools`, and `questions`.
*/

DROP TABLE IF EXISTS responses;
DROP TABLE IF EXISTS schools;
DROP TABLE IF EXISTS questions;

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
