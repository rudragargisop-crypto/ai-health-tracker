
import os
import numpy as np
import pandas as pd

from datetime import datetime, timedelta


# ==========================================
# PROJECT CONFIGURATION
# ==========================================

DATA_FOLDER = "data"

DATA_FILE = os.path.join(
    DATA_FOLDER,
    "sample_health_data.csv"
)


# ==========================================
# CREATE REQUIRED FOLDERS
# ==========================================

def create_folders():

    os.makedirs(
        DATA_FOLDER,
        exist_ok=True
    )


# ==========================================
# GENERATE FICTIONAL DATA
# ==========================================

def create_dataset(rows=1000):

    np.random.seed(42)

    create_folders()

    # Generate fictional lifestyle records

    steps = np.random.randint(
        1000, 12000, rows
    )

    sleep = np.random.uniform(
        4, 10, rows
    )

    water = np.random.randint(
        1, 12, rows
    )

    activity = np.random.randint(
        0, 90, rows
    )

    # Artificial demonstration index
    # NOT a medical health score

    demo_index = (

        (steps / 12000) * 30

        + (sleep / 10) * 25

        + (water / 12) * 20

        + (activity / 90) * 25

    )

    noise = np.random.normal(
        0, 3, rows
    )

    demo_index = np.clip(
        demo_index + noise,
        0,
        100
    )

    # Generate sample dates

    start_date = (
        datetime.today() -
        timedelta(days=rows)
    )

    dates = [

        start_date + timedelta(days=i)

        for i in range(rows)

    ]

    # Create DataFrame

    df = pd.DataFrame({

        "Date": dates,

        "Steps": steps,

        "Sleep_Hours": sleep.round(2),

        "Water_Cups": water,

        "Activity_Minutes": activity,

        "Demo_Index": demo_index.round(2)

    })

    # Save CSV

    df.to_csv(
        DATA_FILE,
        index=False
    )

    print("Dataset generated successfully!")

    print("\nDataset preview:")

    print(df.head())

    print("\nDataset information:")

    print(df.info())

    print("\nDataset statistics:")

    print(df.describe())

    return df


# ==========================================
# LOAD DATASET
# ==========================================

def load_dataset():

    create_folders()

    if not os.path.exists(DATA_FILE):

        return create_dataset()

    df = pd.read_csv(DATA_FILE)

    df["Date"] = pd.to_datetime(
        df["Date"]
    )

    return df


# ==========================================
# VALIDATE DATASET
# ==========================================

def validate_dataset(df):

    required_columns = [

        "Date",
        "Steps",
        "Sleep_Hours",
        "Water_Cups",
        "Activity_Minutes",
        "Demo_Index"

    ]

    missing = [

        column

        for column in required_columns

        if column not in df.columns

    ]

    if missing:

        raise ValueError(
            f"Missing columns: {missing}"
        )

    if df.isnull().any().any():

        raise ValueError(
            "Dataset contains missing values."
        )

    return True


# ==========================================
# SAVE NEW DEMONSTRATION RECORD
# ==========================================

def save_record(
    steps,
    sleep,
    water,
    activity
):

    create_folders()

    df = load_dataset()

    # Calculate artificial demonstration target

    demo_index = (

        (steps / 12000) * 30

        + (sleep / 10) * 25

        + (water / 12) * 20

        + (activity / 90) * 25

    )

    new_record = pd.DataFrame([{

        "Date": datetime.today(),

        "Steps": steps,

        "Sleep_Hours": sleep,

        "Water_Cups": water,

        "Activity_Minutes": activity,

        "Demo_Index": round(
            float(np.clip(demo_index, 0, 100)),
            2
        )

    }])

    df = pd.concat(
        [df, new_record],
        ignore_index=True
    )

    df.to_csv(
        DATA_FILE,
        index=False
    )

    return new_record


# ==========================================
# RUN FILE DIRECTLY
# ==========================================

if __name__ == "__main__":

    dataset = create_dataset()

    validate_dataset(dataset)

    print("\nData preparation completed!")
