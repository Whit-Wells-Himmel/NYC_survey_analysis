import pandas as pd
from pathlib import Path
from download import RAW

CLEAN = Path(__file__).resolve().parents[1] / "data" / "clean"

STUDENT_CODES = ["s_q27_P", "s_q28_P", "s_q45_P"]
TEACHER_CODES = ["t_q46_P", "t_q45_P", "t_q47_P"]
QUESTION_MAP = {
    "s_q27_P": "fair_race", "t_q46_P":  "fair_race", 
    "s_q28_P": "fair_gender",  "t_q45_P":  "fair_gender",
    "s_q45_P": "bullying", "t_q47_P": "bullying",
}

def load_survey(path, sheet_name, codes) -> pd.DataFrame:
    """Reads the survey and the 'Pos & Neg %' tab, renames columns and filters
    for our chosen % Pos questions"""

    survey = pd.read_excel(path, sheet_name=sheet_name, header=2)
    renamed_cols = ["dbn", "school_name", "n_responses", "response_rate"] 
    survey.columns = renamed_cols + list(survey.columns[4:])
    survey_filtered = survey[["dbn", "n_responses"] + codes].copy()
    return survey_filtered

def to_long(df, respondent, question_map) -> pd.DataFrame:
    """Reshapes the dataframe to one row per school per question."""
    long = df.melt(id_vars=["dbn", "n_responses"], var_name="code", value_name="pct_positive")
    long["question"] = long["code"].map(question_map)
    long["respondent"] = respondent
    long = long.dropna(subset=["pct_positive"])
    long_filtered = long[["dbn", "respondent", "question", "n_responses", "pct_positive"]].copy().reset_index(drop=True)
    return long_filtered

def load_schools(path) -> pd.DataFrame:
    """Reads the `School` tab on the demographic snapshot, keeps relevant row and 
    columns, and adds a size group."""

    schools = pd.read_excel(path, sheet_name="School")
    schools_2025_26 = schools[schools["Year"] == "2025-26"]
    schools_2025_26_filtered = (schools_2025_26[["DBN", "School Name", "Total Enrollment"]]
                                 .rename(columns={"DBN": "dbn", 
                                                  "School Name": "school_name", 
                                                  "Total Enrollment": "enrollment"})
                                .copy())
    schools_2025_26_filtered["size_group"] = pd.cut(
        schools_2025_26_filtered["enrollment"],
        bins=[0, 300, 1000, float("inf")],
        labels=["small", "medium", "large"],
        right=False
    )
    
    return schools_2025_26_filtered


def main() -> None:
    CLEAN.mkdir(parents=True, exist_ok=True)
    student_df = load_survey(RAW / "survey_2026_student.xlsx", "Student Pos & Neg %", STUDENT_CODES)
    teacher_df = load_survey(RAW / "survey_2026_teacher.xlsx", "Teacher Pos & Neg %", TEACHER_CODES)
    student_long = to_long(student_df, "student", QUESTION_MAP)
    teacher_long = to_long(teacher_df, "teacher", QUESTION_MAP)
    responses = pd.concat([student_long, teacher_long], ignore_index=True)
    schools = load_schools(RAW / "demographic_snapshot_2022_2026.xlsx")
    questions = pd.DataFrame([
            {"question": "fair_race", 
            "label": "Fair treatment: race & culture",
            "student_code": "s_q27",
            "student_text": "How many of your teachers treat students of different races, cultures, or backgrounds equally?",
            "teacher_code": "t_q46",
            "teacher_text": "School staff treat students of different races, cultures, or backgrounds equally."},
            {"question": "fair_gender", 
            "label": "Fair treatment: gender and sexual orientation",
            "student_code": "s_q28",
            "student_text": "How many of your teachers treat students of different genders and/or sexual orientations equally?",
            "teacher_code": "t_q45",
            "teacher_text": "School staff treat students of different genders, gender identities and expressions and sexual orientations equally."},
            {"question": "bullying", 
            "label": "Bullying is rare",
            "student_code": "s_q45",
            "student_text": "How often do students at this school harass, bully, or intimidate other students?",
            "teacher_code": "t_q47",
            "teacher_text": "At this school students harass, bully, or intimidate other students."},
    ])
    outputs = {"responses": responses, "schools": schools, "questions": questions}
    for name, df in outputs.items():
        df.to_csv(CLEAN / f"{name}.csv", index=False)
        print(f"Saved {name}.csv: {len(df):,} rows")
    print("Next step: python src/load_db.py")

if __name__ == "__main__":
    main()
