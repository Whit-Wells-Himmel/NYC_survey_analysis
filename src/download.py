from pathlib import Path
import requests

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"

FILES = {
    "survey_2026_student.xlsx": "https://infohub.nyced.org/docs/default-source/default-document-library/2026-public-data-file-student.xlsx",
    "survey_2026_teacher.xlsx": "https://infohub.nyced.org/docs/default-source/default-document-library/2026-public-data-file-teacher.xlsx",
    "demographic_snapshot_2022_2026.xlsx": "https://infohub.nyced.org/docs/default-source/default-document-library/demographic-snapshot-2021-22-to-2025-26-public.xlsx",
}

def download_file(url: str, dest: Path) -> None:
    """Requests the survey data and writes it to file. Skips download if the 
    file already exists."""
    if dest.exists():
        print(f"{dest.name} is already downloaded. Moving on...")
        return
    print(f"Downloading file at {url}")
    response = requests.get(url, timeout=30, headers={"User-Agent": "NYC_survey_analysis"})
    response.raise_for_status()
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(response.content)
    print(f"Saved {dest.name} to {dest.parent}")

def main() -> None:
    for filename, url in FILES.items():
        download_file(url, RAW / filename)
    print("Raw data files saved. Time to clean!")

if __name__ == "__main__":
    main()
    