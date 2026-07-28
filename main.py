"""
NYC Taxi Data Analysis Pipeline

Workflow:
1. Validate dataset
2. Load raw dataset
3. Dataset overview
4. Missingness analysis
5. Data cleaning
6. Save cleaned dataset
7. Data visualization
8. Business analysis

This file controls the complete execution
of the project pipeline.
"""


from pathlib import Path

import pandas as pd


# Data validation
from src.utils import validate_dataset


# Data cleaning functions
from src.data_cleaning import (
    clean_data,
    missingness_correlation
)


#Visualization pipeline
from src.visualization import ( run_eda_pipeline)


# Business analysis functions
from src.business_analysis import (
    peak_demand_hour,
    weekend_vs_weekday,
    payment_type_tip_analysis,
    trip_duration_analysis,
    distance_group_analysis
)



# ============================================================
# MAIN PIPELINE FUNCTION
# ============================================================

def main() -> None:
    """
    Execute the complete NYC taxi data analysis pipeline.

    Steps:
    - Load raw dataset
    - Explore dataset structure
    - Analyze missing values
    - Clean dataset
    - Generate visualizations
    - Answer business questions

    Exception handling is included to prevent
    unexpected pipeline failure.
    """


    try:


        # ----------------------------------------------------
        # Dataset Path Validation
        # ----------------------------------------------------

        dataset_path = Path(
            "data/raw/yellow_tripdata_2025-01.parquet"
        )


        dataset_path = validate_dataset(
            dataset_path
        )



        # ----------------------------------------------------
        # Load Dataset
        # ----------------------------------------------------

        print("\nLoading dataset...")


        try:

            df = pd.read_parquet(
                dataset_path
            )

            print(
                "Dataset loaded successfully."
            )


        except Exception as error:

            print(
                f"Dataset loading failed: {error}"
            )

            return



        # ----------------------------------------------------
        # Raw Dataset Overview
        # ----------------------------------------------------

        print("\n")
        print("=" * 70)
        print("RAW DATASET OVERVIEW")
        print("=" * 70)



        print("\nFirst Five Records")

        print(
            df.head()
        )



        print("\nDataset Shape")

        print(
            f"Rows    : {df.shape[0]:,}"
        )

        print(
            f"Columns : {df.shape[1]}"
        )



        print("\nColumn Names")

        for column in df.columns:

            print(
                f"- {column}"
            )



        print("\nData Types")

        print(
            df.dtypes
        )



        memory_usage = (

            df.memory_usage(
                deep=True
            )
            .sum()

            /

            (1024 ** 2)

        )


        print("\nMemory Usage")

        print(
            f"{memory_usage:.2f} MB"
        )



        print("\nDescriptive Statistics")

        print(
            df.describe()
        )



        # ----------------------------------------------------
        # Missingness Analysis
        # Performed before cleaning
        # ----------------------------------------------------

        print("\n")
        print("=" * 70)
        print("MISSINGNESS ANALYSIS")
        print("=" * 70)



        missingness_correlation(

            df,

            "passenger_count",

            "VendorID"

        )



        missingness_correlation(

            df,

            "passenger_count",

            "payment_type"

        )



        # ----------------------------------------------------
        # Data Cleaning
        # ----------------------------------------------------

        print("\nStarting data cleaning...")
        cleaned_df, cleaning_report = clean_data(df)
        print("\nCleaning completed successfully.")
        print("Cleaned Dataset Shape:")
        print(cleaned_df.shape)
        print( "\nCleaning Report:")
        print(pd.Series(cleaning_report))


        # ----------------------------------------------------
        # Data Visualization
        # ----------------------------------------------------

        print("\nStarting visualization...")


        run_eda_pipeline(cleaned_df)


        print("Visualization completed.")



        # ----------------------------------------------------
        # Business Analysis
        # ----------------------------------------------------

        print("\nStarting business analysis...")



        peak_demand_hour(
            cleaned_df
        )



        weekend_vs_weekday(
            cleaned_df
        )



        payment_type_tip_analysis(
            cleaned_df
        )



        trip_duration_analysis(
            cleaned_df
        )



        distance_group_analysis(
            cleaned_df
        )



        print("\n")
        print("=" * 70)
        print("COMPLETE PIPELINE FINISHED SUCCESSFULLY")
        print("=" * 70)



    except Exception as error:


        print("\n")
        print("=" * 70)

        print(
            "PIPELINE FAILED"
        )

        print(
            f"Reason: {error}"
        )

        print("=" * 70)




# ============================================================
# PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":

    main()