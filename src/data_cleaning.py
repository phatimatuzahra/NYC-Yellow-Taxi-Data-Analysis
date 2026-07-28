"""
NYC Taxi Dataset Cleaning Pipeline

This module performs:
1. Data loading
2. Duplicate removal
3. Data type correction
4. Missing value analysis
5. Cleaning statistics tracking

"""

import pandas as pd
from typing import Dict, Tuple


# ============================================================
# GLOBAL CLEANING REPORT
# ============================================================

cleaning_report: Dict[str, int] = {}


# ============================================================
# DATA LOADING
# ============================================================

def load_data(file_path: str) -> pd.DataFrame:
    """
    Load dataset from a CSV file safely.

    """

    try:
        df = pd.read_csv(file_path)

        print("=" * 60)
        print("DATA LOADING SUCCESSFUL")
        print("=" * 60)

        print(f"Rows    : {len(df):,}")
        print(f"Columns : {len(df.columns)}")

        return df


    except FileNotFoundError:

        raise FileNotFoundError(
            f"Dataset not found at location: {file_path}"
        )


    except Exception as error:

        raise Exception(
            f"Unexpected error while loading dataset: {error}"
        )



# ============================================================
# ROW CHANGE LOGGER
# ============================================================

def log_row_change(
    step_name: str,
    before_rows: int,
    after_rows: int
) -> None:
    """
    Record the effect of a cleaning operation.

    step_name : str
        Cleaning operation name.

    before_rows : int
        Number of rows before operation.

    after_rows : int
        Number of rows after operation.
    """

    removed = before_rows - after_rows

    cleaning_report[step_name] = removed


    print("\n" + "=" * 60)
    print(step_name)
    print("=" * 60)

    print(f"Rows Before : {before_rows:,}")
    print(f"Rows After  : {after_rows:,}")
    print(f"Rows Removed: {removed:,}")



# ============================================================
# DUPLICATE REMOVAL
# ============================================================

def remove_duplicates(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Remove completely duplicated records.

    Duplicate trips provide no additional information
    and can bias statistical analysis, therefore they
    are removed.

    """

    try:

        before = len(df)

        duplicate_count = df.duplicated().sum()

        print(
            f"\nDuplicate records detected: "
            f"{duplicate_count:,}"
        )


        df = df.drop_duplicates()


        log_row_change(
            "Duplicate Removal",
            before,
            len(df)
        )


        return df


    except Exception as error:

        raise Exception(
            f"Duplicate removal failed: {error}"
        )



# ============================================================
# DATA TYPE CONVERSION
# ============================================================

def fix_data_types(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Convert dataset columns into correct formats.

    Datetime columns are converted because time-based
    calculations require valid datetime objects.

    Numeric conversion uses errors='coerce' so invalid
    text values become missing values instead of causing
    pipeline failure.

    """

    try:

        datetime_columns = [
            "tpep_pickup_datetime",
            "tpep_dropoff_datetime"
        ]


        categorical_columns = [
            "VendorID",
            "RatecodeID",
            "store_and_fwd_flag",
            "payment_type"
        ]


        numeric_columns = [
            "passenger_count",
            "trip_distance",
            "fare_amount",
            "tip_amount",
            "total_amount"
        ]


        print("\n" + "=" * 60)
        print("DATA TYPE CONVERSION")
        print("=" * 60)



        for column in datetime_columns:

            if column in df.columns:

                df[column] = pd.to_datetime(
                    df[column],
                    errors="coerce"
                )

                print(
                    f"{column} converted to datetime"
                )



        for column in categorical_columns:

            if column in df.columns:

                df[column] = df[column].astype(
                    "category"
                )

                print(
                    f"{column} converted to category"
                )



        for column in numeric_columns:

            if column in df.columns:

                df[column] = pd.to_numeric(
                    df[column],
                    errors="coerce"
                )

                print(
                    f"{column} converted to numeric"
                )


        return df


    except Exception as error:

        raise Exception(
            f"Data type conversion failed: {error}"
        )



# ============================================================
# MISSING VALUE ANALYSIS
# ============================================================

def analyze_missing_values(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate missing values and percentages.

    This provides quantitative evidence for cleaning
    decisions instead of relying only on visual plots.

    """

    try:

        summary = pd.DataFrame({

            "Missing Count":
                df.isnull().sum(),

            "Missing Percentage":
                (
                    df.isnull()
                    .mean()
                    .mul(100)
                    .round(2)
                )

        })


        summary = summary[
            summary["Missing Count"] > 0
        ]


        print("\n" + "=" * 60)
        print("MISSING VALUE SUMMARY")
        print("=" * 60)


        if summary.empty:

            print(
                "No missing values detected."
            )

        else:

            print(summary)



        return summary


    except Exception as error:

        raise Exception(
            f"Missing value analysis failed: {error}"
        )
# ============================================================
# MISSINGNESS COMPARISON ANALYSIS
# ============================================================

def missingness_correlation(
    df: pd.DataFrame,
    missing_column: str,
    compare_column: str
) -> None:
    """
    Compare feature distribution between rows where
    a column is missing and rows where it is available.

    This helps determine whether missing values are
    randomly distributed or related to other variables.

    """

    try:

        if (
            missing_column not in df.columns or
            compare_column not in df.columns
        ):
            print(
                "Required columns not available "
                "for missingness analysis."
            )
            return


        missing = df[
            df[missing_column].isna()
        ]

        available = df[
            df[missing_column].notna()
        ]


        print("\n" + "=" * 60)
        print(
            f"MISSINGNESS ANALYSIS: {missing_column}"
        )
        print("=" * 60)


        print(
            f"Rows with missing values: "
            f"{len(missing):,}"
        )

        print(
            f"Rows without missing values: "
            f"{len(available):,}"
        )


        print(
            f"\n{compare_column} distribution "
            "when value is missing:"
        )


        print(
            missing[compare_column]
            .value_counts(normalize=True)
            .mul(100)
            .round(2)
        )


        print(
            f"\n{compare_column} distribution "
            "when value is available:"
        )


        print(
            available[compare_column]
            .value_counts(normalize=True)
            .mul(100)
            .round(2)
        )


    except Exception as error:

        print(
            f"Missingness analysis failed: {error}"
        )



# ============================================================
# MISSING VALUE HANDLING
# ============================================================

def handle_missing_values(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Handle missing values using appropriate strategies.

    Cleaning decisions:

- Passenger count:
    Missing values are filled with the median value because
    passenger numbers are numerical, and the median is not
    affected much by very high or very low values.

- Categorical variables:
    Missing category values are filled with the most common
    value because it represents the option that appears most
    frequently in the dataset.

- Financial surcharge columns:
    Missing values are replaced with 0 because a missing charge
    usually means that no extra fee was applied.

- Timestamp and location fields:
    Rows with missing time or location information are removed
    because these values cannot be accurately guessed or recreated.

    """

    try:

        print("\n" + "=" * 60)
        print("MISSING VALUE HANDLING")
        print("=" * 60)



        # -------------------------------
        # Numerical feature
        # -------------------------------

        if "passenger_count" in df.columns:

            missing_count = (
                df["passenger_count"]
                .isna()
                .sum()
            )


            if missing_count > 0:

                median_value = (
                    df["passenger_count"]
                    .median()
                )


                df["passenger_count"] = (
                    df["passenger_count"]
                    .fillna(median_value)
                )


                cleaning_report[
                    "Passenger count values imputed"
                ] = missing_count


                print(
                    f"Passenger count filled: "
                    f"{missing_count:,}"
                )



        # -------------------------------
        # Categorical features
        # -------------------------------

        categorical_fill = [
            "RatecodeID",
            "store_and_fwd_flag"
        ]


        for column in categorical_fill:


            if column in df.columns:


                missing_count = (
                    df[column]
                    .isna()
                    .sum()
                )


                if missing_count > 0:


                    mode_values = (
                        df[column]
                        .mode()
                    )


                    if not mode_values.empty:

                        df[column] = (
                            df[column]
                            .fillna(
                                mode_values.iloc[0]
                            )
                        )


                        cleaning_report[
                            f"{column} imputed"
                        ] = missing_count



        # -------------------------------
        # Zero replacement columns
        # -------------------------------

        zero_columns = [
            "congestion_surcharge",
            "Airport_fee"
        ]


        for column in zero_columns:


            if column in df.columns:


                missing_count = (
                    df[column]
                    .isna()
                    .sum()
                )


                if missing_count > 0:


                    df[column] = (
                        df[column]
                        .fillna(0)
                    )


                    cleaning_report[
                        f"{column} replaced with zero"
                    ] = missing_count



        # -------------------------------
        # Remove unreliable records
        # -------------------------------

        drop_columns = [
            "tpep_pickup_datetime",
            "tpep_dropoff_datetime",
            "PULocationID",
            "DOLocationID"
        ]


        existing_columns = [
            col for col in drop_columns
            if col in df.columns
        ]


        before = len(df)


        df = df.dropna(
            subset=existing_columns
        )


        log_row_change(
            "Removed rows with missing critical fields",
            before,
            len(df)
        )


        return df


    except Exception as error:

        raise Exception(
            f"Missing value handling failed: {error}"
        )



# ============================================================
# INVALID RECORD REMOVAL
# ============================================================

def remove_invalid_rows(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Remove logically impossible taxi records.

    Rules:
    - Negative fare is impossible.
    - Negative distance is impossible.
    - Zero passengers are invalid trips.
    - Drop-off cannot happen before pickup.
    """

    try:

        print("\n" + "=" * 60)
        print("INVALID RECORD REMOVAL")
        print("=" * 60)



        filters = [

            (
                "Negative Fare Removed",
                df["fare_amount"] >= 0
            ),

            (
                "Negative Distance Removed",
                df["trip_distance"] >= 0
            ),

            (
                "Zero Passenger Trips Removed",
                df["passenger_count"] > 0
            ),

            (
                "Invalid Time Sequence Removed",
                df["tpep_dropoff_datetime"]
                >=
                df["tpep_pickup_datetime"]
            )

        ]



        for name, condition in filters:


            before = len(df)


            df = df[condition]


            log_row_change(
                name,
                before,
                len(df)
            )


        return df



    except Exception as error:

        raise Exception(
            f"Invalid row removal failed: {error}"
        )



# ============================================================
# COMPLETE CLEANING PIPELINE
# ============================================================

def clean_data(
    df: pd.DataFrame
) -> Tuple[pd.DataFrame, dict]:
    """
    Execute complete cleaning workflow.

    """

    try:

        print("\n")
        print("=" * 70)
        print("NYC TAXI DATA CLEANING PIPELINE")
        print("=" * 70)


        original_rows = len(df)



        df = remove_duplicates(df)


        df = fix_data_types(df)


        analyze_missing_values(df)



        missingness_correlation(
            df,
            "passenger_count",
            "VendorID"
        )


        df = handle_missing_values(df)


        df = remove_invalid_rows(df)



        final_rows = len(df)


        retention = (
            final_rows /
            original_rows
        ) * 100



        cleaning_report[
            "Original Rows"
        ] = original_rows


        cleaning_report[
            "Final Rows"
        ] = final_rows


        cleaning_report[
            "Data Retention Percentage"
        ] = round(retention,2)



        print("\n")
        print("=" * 70)
        print("CLEANING COMPLETED")
        print("=" * 70)


        print(
            f"Final Dataset Shape: {df.shape}"
        )


        print("\nCleaning Summary:")
        print(
            pd.Series(cleaning_report)
        )


        return df, cleaning_report



    except Exception as error:

        raise Exception(
            f"Cleaning pipeline failed: {error}"
        )



# ============================================================
# PROGRAM EXECUTION
# ============================================================

if __name__ == "__main__":

    try:

        file_path = "yellow_tripdata.csv"


        df = load_data(
            file_path
        )


        cleaned_df, report = clean_data(
            df
        )


        cleaned_df.to_csv(
            "cleaned_taxi_data.csv",
            index=False
        )


        print(
            "\nCleaned dataset saved successfully."
        )


    except Exception as error:

        print(
            "\nPipeline failed:"
        )

        print(error)