"""
Ogun State General Hospital — Data Cleaning, Outlier Remediation & Analysis Pipeline
Author: Data Analytics Portfolio Project
Dataset: 2023–2025 Synthetic Clinical & Hospital Encounter Records (5,000 raw visits -> 4,960 clean visits)
"""

import pandas as pd
import numpy as np


def clean_state(val: str) -> str:
    s = str(val).strip().lower()
    if "ogun" in s:
        return "Ogun"
    if "lagos" in s:
        return "Lagos"
    if "oyo" in s:
        return "Oyo"
    if "osun" in s:
        return "Osun"
    if "ondo" in s:
        return "Ondo"
    return "Other"


def run_pipeline(raw_dir: str = "data/raw", output_csv: str = "data/cleaned_hospital_visits.csv") -> pd.DataFrame:
    visits = pd.read_csv(f"{raw_dir}/hospital_visits.csv")
    patients = pd.read_csv(f"{raw_dir}/dim_patients.csv")
    diseases = pd.read_csv(f"{raw_dir}/dim_diseases.csv")
    depts = pd.read_csv(f"{raw_dir}/dim_departments.csv")

    # 1. Remove exact duplicate encounters (ignoring visit_id)
    visit_cols_no_id = [c for c in visits.columns if c != "visit_id"]
    visits_clean = visits.drop_duplicates(subset=visit_cols_no_id).copy()

    # 2. Standardize date & categorical text fields
    visits_clean["visit_date"] = pd.to_datetime(visits_clean["visit_date"])
    visits_clean["Year"] = visits_clean["visit_date"].dt.year
    visits_clean["Month"] = visits_clean["visit_date"].dt.month
    visits_clean["Year_Month"] = visits_clean["visit_date"].dt.strftime("%Y-%m")
    visits_clean["admission_type_clean"] = (
        visits_clean["admission_type"].astype(str).str.strip().str.replace("In-patient", "Inpatient", case=False)
    )
    visits_clean["outcome_clean"] = visits_clean["outcome"].apply(
        lambda x: x.strip().capitalize() if pd.notna(x) else np.nan
    )

    gender_map = {"female": "Female", "f": "Female", "male": "Male", "m": "Male"}
    patients["gender_clean"] = patients["gender"].astype(str).str.strip().str.lower().map(gender_map)
    patients["state_clean"] = patients["state_of_residence"].apply(clean_state)

    # 3. Nullify biologically implausible demographic & vital-sign outliers
    patients["age_clean"] = np.where((patients["age"] < 0) | (patients["age"] > 110), np.nan, patients["age"])
    patients["bmi_clean"] = np.where((patients["bmi"] < 10) | (patients["bmi"] > 50), np.nan, patients["bmi"])
    visits_clean["temp_clean"] = np.where(
        (visits_clean["temperature_c"] < 34) | (visits_clean["temperature_c"] > 42), np.nan, visits_clean["temperature_c"]
    )
    visits_clean["sbp_clean"] = np.where(
        (visits_clean["systolic_bp"] < 60) | (visits_clean["systolic_bp"] > 250), np.nan, visits_clean["systolic_bp"]
    )
    visits_clean["glucose_clean"] = np.where(
        (visits_clean["fasting_glucose_mgdl"] < 30) | (visits_clean["fasting_glucose_mgdl"] > 600),
        np.nan,
        visits_clean["fasting_glucose_mgdl"],
    )

    # 4. Join dimension tables
    df = (
        visits_clean.merge(diseases, on="disease_id", how="left")
        .merge(depts, on="department_id", how="left")
        .merge(patients, on="patient_id", how="left")
    )

    # 5. Normalize 8x billing multiplier outliers using group medians
    group_med = df.groupby(["disease_name", "admission_type_clean", "severity"])["treatment_cost_ngn"].transform("median")
    df["cost_clean"] = np.where((df["treatment_cost_ngn"] / group_med) > 4, df["treatment_cost_ngn"] / 8.0, df["treatment_cost_ngn"])

    df.to_csv(output_csv, index=False)
    print(f"Saved {len(df):,} clean records to {output_csv}")
    return df


if __name__ == "__main__":
    run_pipeline()
