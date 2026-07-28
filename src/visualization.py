"""
NYC Taxi Dataset - Visualization Pipeline

This module performs:
1. Univariate analysis
    - Numerical features using Histogram + KDE
    - Categorical features using Countplot

2. Bivariate analysis
    - Numerical vs Numerical using meaningful Scatterplots
    - Numerical vs Categorical using Boxplots and Violinplots

"""


import os

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns



# ------------------------------------------------------------
# Visualization Style
# ------------------------------------------------------------

sns.set_theme(style="whitegrid")



# ------------------------------------------------------------
# Create Image Folder
# ------------------------------------------------------------

def create_image_folder() -> None:
    """
    Create folder to save visualization images.
    """

    try:

        os.makedirs(
            "images",
            exist_ok=True
        )

    except Exception as error:

        raise Exception(
            f"Image folder creation failed: {error}"
        )



# ------------------------------------------------------------
# Identify Columns
# ------------------------------------------------------------

def get_numerical_columns(
    df: pd.DataFrame
):
    """
    Return numerical columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    Index
        Numerical feature names.
    """

    return df.select_dtypes(
        include="number"
    ).columns



def get_categorical_columns(
    df: pd.DataFrame
):
    """
    Return categorical columns.

    Parameters
    ----------
    df : pandas.DataFrame

    Returns
    -------
    Index
        Categorical feature names.
    """

    return df.select_dtypes(
        include=["object","category"]
    ).columns



# ============================================================
# UNIVARIATE ANALYSIS
# ============================================================


def plot_numerical_features(
    df: pd.DataFrame
) -> None:
    """
    Create histogram with KDE for every numerical feature.

    Histogram shows frequency distribution.
    KDE shows the overall distribution shape.
    """

    create_image_folder()


    numerical_columns = get_numerical_columns(df)


    for column in numerical_columns:

        try:

            plt.figure(
                figsize=(8,5)
            )


            sns.histplot(
                data=df,
                x=column,
                kde=True,
                bins=40
            )


            plt.title(
                f"Distribution of {column}"
            )


            plt.tight_layout()


            plt.savefig(
                f"images/{column}_histogram_kde.png",
                dpi=300
            )


            plt.close()


        except Exception as error:

            print(
                f"Numerical plot failed for {column}: {error}"
            )



def plot_categorical_features(
    df: pd.DataFrame
) -> None:
    """
    Create count plots for every categorical feature.

    Countplot displays frequency of each category.
    """

    create_image_folder()


    categorical_columns = get_categorical_columns(df)


    for column in categorical_columns:

        try:

            plt.figure(
                figsize=(8,5)
            )


            sns.countplot(
                data=df,
                x=column
            )


            plt.title(
                f"Frequency of {column}"
            )


            plt.xticks(
                rotation=45
            )


            plt.tight_layout()


            plt.savefig(
                f"images/{column}_countplot.png",
                dpi=300
            )


            plt.close()


        except Exception as error:

            print(
                f"Categorical plot failed for {column}: {error}"
            )



# ============================================================
# BIVARIATE ANALYSIS
# ============================================================


def plot_meaningful_scatterplots(
    df: pd.DataFrame
) -> None:
    """
    Create scatter plots for numerical relationships.

    """

    create_image_folder()


    meaningful_pairs = [

        # Distance and cost relationship
        (
            "trip_distance",
            "fare_amount"
        ),

        # Distance and total payment
        (
            "trip_distance",
            "total_amount"
        ),

        # Fare and tip relationship
        (
            "fare_amount",
            "tip_amount"
        ),

        # Fare and total amount relationship
        (
            "fare_amount",
            "total_amount"
        )

    ]


    for x_column,y_column in meaningful_pairs:


        try:


            if (
                x_column not in df.columns
                or
                y_column not in df.columns
            ):
                continue


            plt.figure(
                figsize=(8,5)
            )


            sns.scatterplot(
                data=df,
                x=x_column,
                y=y_column,
                alpha=0.3
            )


            plt.title(
                f"{y_column} vs {x_column}"
            )


            plt.tight_layout()


            plt.savefig(
                f"images/{x_column}_vs_{y_column}_scatter.png",
                dpi=300
            )


            plt.close()



        except Exception as error:

            print(
                f"Scatter plot failed: {error}"
            )



def plot_meaningful_boxplots(
    df: pd.DataFrame
) -> None:
    """
    Compare numerical distributions across
    categorical groups.

    Boxplots are used because they show:
    - Median
    - Spread
    - Possible outliers
    """


    create_image_folder()


    meaningful_pairs = [

        (
            "payment_type",
            "fare_amount"
        ),

        (
            "payment_type",
            "tip_amount"
        ),

        (
            "VendorID",
            "trip_distance"
        ),

        (
            "RatecodeID",
            "total_amount"
        )

    ]



    for category,numeric in meaningful_pairs:


        try:


            if (
                category not in df.columns
                or
                numeric not in df.columns
            ):
                continue



            plt.figure(
                figsize=(8,5)
            )


            sns.boxplot(
                data=df,
                x=category,
                y=numeric
            )


            plt.title(
                f"{numeric} by {category}"
            )


            plt.xticks(
                rotation=45
            )


            plt.tight_layout()


            plt.savefig(
                f"images/{numeric}_by_{category}_boxplot.png",
                dpi=300
            )


            plt.close()



        except Exception as error:

            print(
                f"Boxplot failed: {error}"
            )



def plot_meaningful_violinplots(
    df: pd.DataFrame
) -> None:
    """
    Create violin plots for selected numerical
    and categorical relationships.

    Violin plots show distribution density.
    """


    create_image_folder()


    meaningful_pairs = [

        (
            "payment_type",
            "fare_amount"
        ),

        (
            "VendorID",
            "trip_distance"
        )

    ]


    for category,numeric in meaningful_pairs:


        try:


            if (
                category not in df.columns
                or
                numeric not in df.columns
            ):
                continue



            plt.figure(
                figsize=(8,5)
            )


            sns.violinplot(
                data=df,
                x=category,
                y=numeric
            )


            plt.title(
                f"{numeric} Distribution by {category}"
            )


            plt.xticks(
                rotation=45
            )


            plt.tight_layout()


            plt.savefig(
                f"images/{numeric}_{category}_violin.png",
                dpi=300
            )


            plt.close()



        except Exception as error:

            print(
                f"Violin plot failed: {error}"
            )



# ============================================================
# CORRELATION ANALYSIS
# ============================================================


def plot_correlation_heatmap(
    df: pd.DataFrame
) -> None:
    """
    Generate correlation heatmap for numerical features.

    """


    create_image_folder()


    try:


        numerical_df = df.select_dtypes(
            include="number"
        )


        correlation = numerical_df.corr()



        plt.figure(
            figsize=(12,8)
        )


        sns.heatmap(
            correlation,
            annot=True,
            fmt=".2f"
        )


        plt.title(
            "Numerical Feature Correlation"
        )


        plt.tight_layout()


        plt.savefig(
            "images/correlation_heatmap.png",
            dpi=300
        )


        plt.close()



    except Exception as error:

        print(
            f"Correlation heatmap failed: {error}"
        )
# ============================================================
# COMBINE PLOTS FOR REPORT
# ============================================================

import matplotlib.image as mpimg


def combine_report_plots(
    images: list,
    titles: list,
    output_file: str
) -> None:
    """
    Combine four existing plots into one figure.

    """

    create_image_folder()

    try:

        fig, axes = plt.subplots(
            2,
            2,
            figsize=(12,10)
        )

        for ax, image_path, title in zip(
            axes.flat,
            images,
            titles
        ):

            image = mpimg.imread(image_path)

            ax.imshow(image)

            ax.set_title(
                title,
                fontsize=12
            )

            ax.axis("off")

        plt.tight_layout()

        plt.savefig(
            output_file,
            dpi=300,
            bbox_inches="tight"
        )

        plt.close()

        print(f"Saved: {output_file}")

    except Exception as error:

        print(
            f"Figure creation failed: {error}"
        )
def detect_outliers_iqr(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Detect outliers using the IQR method.

    Outliers are only flagged, not removed.
    """

    numerical_columns = get_numerical_columns(df)

    results = []

    total_rows = len(df)

    # Tracks whether each row has an outlier in any numerical feature
    flagged_rows = pd.Series(False, index=df.index)

    for column in numerical_columns:

        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)

        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        outliers = (
            (df[column] < lower) |
            (df[column] > upper)
        )

        # Update overall flagged rows
        flagged_rows |= outliers

        count = outliers.sum()

        percentage = (count / total_rows) * 100

        results.append({
            "Feature": column,
            "Outliers": count,
            "Percentage (%)": round(percentage, 2),
            "Action": "Kept"
        })

    report = pd.DataFrame(results)

    # Total unique rows flagged
    total_flagged = flagged_rows.sum()
    total_percentage = (total_flagged / total_rows) * 100

    print("\n========== OUTLIER REPORT ==========\n")
    print(report)

    print("\n-----------------------------------")
    print(f"Total rows: {total_rows}")
    print(f"Rows flagged as outliers: {total_flagged}")
    print(f"Percentage of rows flagged: {total_percentage:.2f}%")
    print("Action: Kept (No rows removed)")
    print("-----------------------------------")

    report.to_csv(
        "images/outlier_report.csv",
        index=False
    )

    return report


# ============================================================
# COMPLETE VISUALIZATION PIPELINE
# ============================================================


def run_eda_pipeline(
    df: pd.DataFrame
) -> None:
    """
    Execute complete visualization workflow.
    """


    try:

        print(
            "Starting Visualization Pipeline..."
        )


        # Univariate Analysis

        plot_numerical_features(df)

        plot_categorical_features(df)



        # Bivariate Analysis

        plot_meaningful_scatterplots(df)

        plot_meaningful_boxplots(df)

        plot_meaningful_violinplots(df)

        # Correlation

        plot_correlation_heatmap(df)

        #Outlier Detection
        detect_outliers_iqr(df)

        #Figure combination for report
        combine_report_plots(

    images=[
        "images/fare_amount_histogram_kde.png",
        "images/trip_distance_histogram_kde.png",
        "images/total_amount_histogram_kde.png",
        "images/tip_amount_histogram_kde.png"
    ],

    titles=[
        "(a) Fare Amount",
        "(b) Trip Distance",
        "(c) Total Amount",
        "(d) Tip Amount"
    ],

    output_file="images/Figure1_Numerical_Variables.png"

)
        combine_report_plots(

    images=[
        "images/payment_type_countplot.png",
        "images/VendorID_countplot.png",
        "images/RatecodeID_countplot.png",
        "images/store_and_fwd_flag_countplot.png"
    ],

    titles=[
        "(a) Payment Type",
        "(b) Vendor ID",
        "(c) Ratecode ID",
        "(d) Store and Forward Flag"
    ],

    output_file="images/Figure2_Categorical_Variables.png"

)
        combine_report_plots(

    images=[
        "images/trip_distance_vs_fare_amount_scatter.png",
        "images/trip_distance_vs_total_amount_scatter.png",
        "images/fare_amount_vs_tip_amount_scatter.png",
        "images/fare_amount_vs_total_amount_scatter.png"
    ],

    titles=[
        "(a) Trip Distance vs Fare Amount",
        "(b) Trip Distance vs Total Amount",
        "(c) Fare Amount vs Tip Amount",
        "(d) Fare Amount vs Total Amount"
    ],

    output_file="images/Figure3_Numerical_vs_Numerical.png"

)
        combine_report_plots(

    images=[
        "images/fare_amount_by_payment_type_boxplot.png",
        "images/tip_amount_by_payment_type_boxplot.png",
        "images/total_amount_by_RatecodeID_boxplot.png",
        "images/trip_distance_by_VendorID_boxplot.png"
    ],

    titles=[
        "(a) Fare Amount by Payment Type",
        "(b) Tip Amount by Payment Type",
        "(c) Total Amount by Ratecode ID",
        "(d) Trip Distance by Vendor ID"
    ],

    output_file="images/Figure4_Numerical_vs_Categorical.png"

)

        print(
            "Visualization Completed Successfully."
        )


    except Exception as error:


        raise Exception(
            f"Visualization pipeline failed: {error}"
        )