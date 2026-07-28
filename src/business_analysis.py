"""
NYC Taxi Dataset - Business Analysis Pipeline

This module answers business questions using:

"""

import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

from scipy.stats import ttest_ind


# ------------------------------------------------------------
# Visualization settings
# ------------------------------------------------------------

sns.set_theme(
    style="whitegrid"
)



# ============================================================
# CREATE IMAGE FOLDER
# ============================================================

def create_image_folder() -> None:
    """
    Create folder for storing generated graphs.

    """

    try:

        os.makedirs(
            "images",
            exist_ok=True
        )

        print(
            "Images folder is ready."
        )


    except Exception as error:

        raise Exception(
            f"Could not create image folder: {error}"
        )



# ============================================================
# CHECK REQUIRED COLUMNS
# ============================================================

def check_columns(
    df: pd.DataFrame,
    required_columns: list
) -> bool:
    """
    Check whether required columns exist.

    """

    missing = [

        column

        for column in required_columns

        if column not in df.columns

    ]


    if missing:

        print(
            f"Missing columns: {missing}"
        )

        return False


    return True



# ============================================================
# BUSINESS QUESTION 1
# PEAK DEMAND HOUR
# ============================================================

def peak_demand_hour(
    df: pd.DataFrame
) -> None:
    """
    Identify the busiest and least busy hours
    of taxi demand.

    Analysis:
    - Extract pickup hour
    - Count trips per hour
    - Compare peak and lowest demand

    Business Use:
    Helps identify hours where more drivers
    or resources may be required.

    """

    try:

        required = [
            "tpep_pickup_datetime"
        ]


        if not check_columns(
            df,
            required
        ):

            return



        create_image_folder()



        data = df.copy()



        # Extract hour from pickup timestamp

        data["pickup_hour"] = (
            data[
                "tpep_pickup_datetime"
            ]
            .dt.hour
        )



        hourly = (

            data
            .groupby(
                "pickup_hour"
            )
            .size()
            .reset_index(
                name="Trips"
            )

        )



        peak = hourly.loc[
            hourly["Trips"]
            .idxmax()
        ]


        slowest = hourly.loc[
            hourly["Trips"]
            .idxmin()
        ]



        ratio = (

            peak["Trips"] /
            slowest["Trips"]

        )



        print("\n")
        print("=" * 70)
        print("BUSINESS QUESTION 1")
        print("Peak Taxi Demand Hour")
        print("=" * 70)



        print(
            f"Peak Hour: "
            f"{int(peak['pickup_hour'])}:00"
        )


        print(
            f"Trips: "
            f"{peak['Trips']:,}"
        )


        print(
            f"\nLowest Demand Hour: "
            f"{int(slowest['pickup_hour'])}:00"
        )


        print(
            f"Trips: "
            f"{slowest['Trips']:,}"
        )


        print(
            f"\nPeak demand is "
            f"{ratio:.2f} times higher "
            f"than the lowest demand hour."
        )



        print(
            "\nBusiness Interpretation:"
        )


        print(
            "Driver availability should be increased "
            "during peak hours to handle higher demand."
        )



        # Visualization

        plt.figure(
            figsize=(10,5)
        )


        sns.barplot(
            data=hourly,
            x="pickup_hour",
            y="Trips"
        )


        plt.title(
            "Taxi Demand by Hour"
        )


        plt.xlabel(
            "Hour of Day"
        )


        plt.ylabel(
            "Number of Trips"
        )


        plt.tight_layout()



        filename = (
            "images/q1_peak_demand_hour.png"
        )


        plt.savefig(
            filename,
            dpi=300
        )


        plt.close()



        print(
            f"\nSaved: {filename}"
        )



    except Exception as error:


        print(
            f"Peak demand analysis failed: {error}"
        )



# ============================================================
# BUSINESS QUESTION 2
# WEEKDAY VS WEEKEND FARE COMPARISON
# ============================================================

def weekend_vs_weekday(
    df: pd.DataFrame
) -> None:
    """
    Compare average taxi fares between
    weekdays and weekends.

    Statistical Method:
    Independent t-test is applied to check
    whether the difference is statistically
    significant.

    """

    try:

        required = [

            "tpep_pickup_datetime",

            "fare_amount"

        ]



        if not check_columns(
            df,
            required
        ):

            return



        create_image_folder()



        data = df.copy()



        data["day"] = (
            data[
                "tpep_pickup_datetime"
            ]
            .dt.day_name()
        )



        weekend_days = [

            "Saturday",
            "Sunday"

        ]



        data["day_type"] = data["day"].apply(

            lambda day:

            "Weekend"

            if day in weekend_days

            else "Weekday"

        )



        average_fare = (

            data
            .groupby(
                "day_type"
            )["fare_amount"]
            .mean()

        )



        weekday = data.loc[

            data["day_type"]
            ==
            "Weekday",

            "fare_amount"

        ]



        weekend = data.loc[

            data["day_type"]
            ==
            "Weekend",

            "fare_amount"

        ]



        statistic, p_value = ttest_ind(

            weekday,

            weekend,

            equal_var=False

        )



        difference = abs(

            average_fare["Weekday"]

            -

            average_fare["Weekend"]

        )



        print("\n")
        print("=" * 70)
        print("BUSINESS QUESTION 2")
        print("Weekday vs Weekend Fare")
        print("=" * 70)



        print(
            average_fare
        )


        print(
            f"\nFare Difference: "
            f"{difference:.2f}"
        )


        print(
            f"P-value: "
            f"{p_value:.5f}"
        )



        if p_value < 0.05:

            print(
                "\nResult:"
            )

            print(
                "The difference between weekday "
                "and weekend fares is statistically significant."
            )


        else:

            print(
                "\nResult:"
            )

            print(
                "The fare difference is not statistically significant."
            )



        plt.figure(
            figsize=(7,5)
        )


        sns.barplot(

            data=data,

            x="day_type",

            y="fare_amount",

            estimator="mean"

        )


        plt.title(
            "Average Fare: Weekday vs Weekend"
        )


        plt.xlabel(
            "Day Type"
        )


        plt.ylabel(
            "Average Fare"
        )


        plt.tight_layout()



        filename = (
            "images/q2_weekday_vs_weekend_fare.png"
        )


        plt.savefig(
            filename,
            dpi=300
        )


        plt.close()



        print(
            f"\nSaved: {filename}"
        )



    except Exception as error:


        print(
            f"Weekend vs weekday analysis failed: {error}"
        )
# ============================================================
# BUSINESS QUESTION 3
# PAYMENT TYPE VS TIP RATE
# ============================================================

def payment_type_tip_analysis(
    df: pd.DataFrame
) -> None:
    """
    Identify which payment type gives the highest
    average tip rate.

    Calculation:
    Tip Rate = (Tip Amount / Fare Amount) * 100

    Business Use:
    Helps understand customer tipping behaviour
    across payment methods.

    """

    try:

        required = [

            "payment_type",

            "fare_amount",

            "tip_amount"

        ]


        if not check_columns(
            df,
            required
        ):

            return



        create_image_folder()



        data = df.copy()



        # Remove zero fares to avoid division by zero

        data = data[
            data["fare_amount"] > 0
        ]



        data["tip_rate"] = (

            data["tip_amount"]

            /

            data["fare_amount"]

        ) * 100



        summary = (

            data
            .groupby("payment_type")
            .agg(

                Average_Tip_Rate=(

                    "tip_rate",

                    "mean"

                ),

                Trips=(

                    "payment_type",

                    "count"

                )

            )

            .reset_index()

        )



        total_trips = len(data)



        summary["Trip Share (%)"] = (

            summary["Trips"]

            /

            total_trips

        ) * 100



        highest = summary.loc[

            summary["Average_Tip_Rate"]
            .idxmax()

        ]



        print("\n")
        print("=" * 70)
        print("BUSINESS QUESTION 3")
        print("Payment Type and Tip Behaviour")
        print("=" * 70)



        print(summary)



        print(
            "\nHighest Average Tip Rate:"
        )


        print(
            f"Payment Type: "
            f"{highest['payment_type']}"
        )


        print(
            f"Average Tip Rate: "
            f"{highest['Average_Tip_Rate']:.2f}%"
        )


        print(
            f"Trip Share: "
            f"{highest['Trip Share (%)']:.2f}%"
        )



        print(
            "\nBusiness Interpretation:"
        )


        print(
            "Payment methods with higher tip rates "
            "may indicate stronger customer engagement."
        )



        plt.figure(
            figsize=(8,5)
        )


        sns.barplot(

            data=summary,

            x="payment_type",

            y="Average_Tip_Rate"

        )


        plt.title(
            "Average Tip Rate by Payment Type"
        )


        plt.xlabel(
            "Payment Type"
        )


        plt.ylabel(
            "Average Tip Rate (%)"
        )


        plt.tight_layout()



        filename = (
            "images/q3_payment_type_tip_rate.png"
        )


        plt.savefig(
            filename,
            dpi=300
        )


        plt.close()



        print(
            f"Saved: {filename}"
        )



    except Exception as error:


        print(
            f"Payment tip analysis failed: {error}"
        )



# ============================================================
# BUSINESS QUESTION 4
# AVERAGE TRIP DURATION BY DAY
# ============================================================

def trip_duration_analysis(
    df: pd.DataFrame
) -> None:
    """
    Calculate average taxi trip duration
    for each day of the week.

    Duration is calculated from pickup
    and drop-off timestamps.

    """

    try:

        required = [

            "tpep_pickup_datetime",

            "tpep_dropoff_datetime"

        ]


        if not check_columns(
            df,
            required
        ):

            return



        create_image_folder()



        data = df.copy()



        data["trip_duration"] = (

            data["tpep_dropoff_datetime"]

            -

            data["tpep_pickup_datetime"]

        ).dt.total_seconds() / 60



        # Remove impossible durations

        data = data[
            data["trip_duration"] > 0
        ]



        data["day"] = (

            data["tpep_pickup_datetime"]

            .dt.day_name()

        )



        order = [

            "Monday",

            "Tuesday",

            "Wednesday",

            "Thursday",

            "Friday",

            "Saturday",

            "Sunday"

        ]



        summary = (

            data
            .groupby("day")
            ["trip_duration"]
            .mean()

            .reindex(order)

            .reset_index()

        )



        print("\n")
        print("=" * 70)
        print("BUSINESS QUESTION 4")
        print("Average Trip Duration by Day")
        print("=" * 70)



        print(summary)



        print(
            "\nBusiness Interpretation:"
        )


        print(
            "Trip duration patterns can help "
            "estimate driver availability and scheduling."
        )



        plt.figure(
            figsize=(9,5)
        )


        sns.barplot(

            data=summary,

            x="day",

            y="trip_duration"

        )


        plt.title(
            "Average Trip Duration by Day"
        )


        plt.xlabel(
            "Day"
        )


        plt.ylabel(
            "Duration (Minutes)"
        )


        plt.xticks(
            rotation=30
        )


        plt.tight_layout()



        filename = (
            "images/q4_trip_duration_by_day.png"
        )


        plt.savefig(
            filename,
            dpi=300
        )


        plt.close()



        print(
            f"Saved: {filename}"
        )



    except Exception as error:


        print(
            f"Trip duration analysis failed: {error}"
        )



# ============================================================
# BUSINESS QUESTION 5
# DISTANCE GROUP COMPARISON
# ============================================================

def distance_group_analysis(
    df: pd.DataFrame
) -> None:
    """
    Compare short trips and longer trips.

    Groups:
    - Under 2 miles
    - 2 miles or more

    Metric:
    Average fare per mile

    """

    try:

        required = [

            "trip_distance",

            "fare_amount"

        ]


        if not check_columns(
            df,
            required
        ):

            return



        create_image_folder()



        data = df.copy()



        data = data[
            data["trip_distance"] > 0
        ]



        data["fare_per_mile"] = (

            data["fare_amount"]

            /

            data["trip_distance"]

        )



        data["Distance Group"] = data[

            "trip_distance"

        ].apply(

            lambda x:

            "Under 2 Miles"

            if x < 2

            else "2 Miles or More"

        )



        summary = (

            data
            .groupby("Distance Group")
            .agg(

                Trips=(

                    "Distance Group",

                    "count"

                ),

                Average_Fare_Per_Mile=(

                    "fare_per_mile",

                    "mean"

                )

            )

            .reset_index()

        )



        summary["Trip Share (%)"] = (

            summary["Trips"]

            /

            len(data)

        ) * 100



        print("\n")
        print("=" * 70)
        print("BUSINESS QUESTION 5")
        print("Distance Group Fare Comparison")
        print("=" * 70)



        print(summary)



        print(
            "\nBusiness Interpretation:"
        )


        print(
            "Fare efficiency differs between short "
            "and long distance trips."
        )



        plt.figure(
            figsize=(8,5)
        )


        sns.barplot(

            data=summary,

            x="Distance Group",

            y="Average_Fare_Per_Mile"

        )


        plt.title(
            "Average Fare per Mile by Distance Group"
        )


        plt.xlabel(
            "Distance Group"
        )


        plt.ylabel(
            "Average Fare per Mile"
        )


        plt.tight_layout()



        filename = (
            "images/q5_fare_per_mile_comparison.png"
        )


        plt.savefig(
            filename,
            dpi=300
        )


        plt.close()



        print(
            f"Saved: {filename}"
        )



    except Exception as error:


        print(
            f"Distance analysis failed: {error}"
        )



# ============================================================
# COMPLETE BUSINESS ANALYSIS PIPELINE
# ============================================================

def run_business_analysis(
    df: pd.DataFrame
) -> None:
    """
    Run all business question analyses.

    """

    try:

        print("\n")
        print("=" * 80)
        print("NYC TAXI BUSINESS ANALYSIS PIPELINE")
        print("=" * 80)


        peak_demand_hour(df)


        weekend_vs_weekday(df)


        payment_type_tip_analysis(df)


        trip_duration_analysis(df)


        distance_group_analysis(df)



        print("\n")
        print("=" * 80)
        print("BUSINESS ANALYSIS COMPLETED")
        print("=" * 80)



    except Exception as error:


        print(
            f"Business analysis pipeline failed: {error}"
        )



# ============================================================
# MAIN EXECUTION
# ============================================================

if __name__ == "__main__":

    try:


        file_path = (
            "cleaned_taxi_data.csv"
        )


        print(
            "Loading dataset..."
        )


        df = pd.read_csv(
            file_path
        )


        run_business_analysis(
            df
        )


    except FileNotFoundError:


        print(
            "Dataset file was not found."
        )


    except Exception as error:


        print(
            f"Program failed: {error}"
        )
        