**NYC Yellow Taxi Data Analysis**

This project performs end-to-end analysis of the NYC Yellow Taxi January 2025 dataset. It includes data preprocessing, exploratory data analysis (EDA), outlier detection, business insights, and visualization.

**Environment Setup**

1. Clone or Download the Project

Download or clone the project to your local machine.

2. Create a Virtual Environment

Windows:

bash
python -m venv venv
venv\Scripts\activate


macOS/Linux:

bash
python3 -m venv venv
source venv/bin/activate

3. Install Required Packages

Install all dependencies using:

bash
pip install -r requirements.txt


If a requirements.txt file is not available, install the required libraries manually:

bash
pip install pandas numpy matplotlib seaborn scipy pyarrow openpyxl

**Running the Project**
Run the complete analysis using:

bash
python main.py

or

bash
python3 main.py

**What main.py Does**

Running 'main.py' executes the complete analysis pipeline:

1. Loads the NYC Yellow Taxi dataset.
2. Cleans and preprocesses the data.
3. Handles missing values and invalid records.
4. Performs exploratory data analysis (EDA).
5. Detects and reports outliers.
6. Generates descriptive statistics.
7. Creates visualizations.
8. Performs business analysis.
9. Saves all generated figures to the **images/** folder.

**Output**

After successful execution:

- Cleaned dataset is generated.
- Charts are saved in the images/ directory.
- Business analysis results are displayed in the console and graphs generated im image folder.
- Statistical summaries and outlier reports are generated.

**Requirements**

- Python 3.10 or later
- pandas
- numpy
- matplotlib
- seaborn
- scipy
- pyarrow
- openpyxl