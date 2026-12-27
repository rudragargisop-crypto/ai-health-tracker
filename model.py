import pandas as pd
import os
import numpy as np
import tensorflow as tf

from sklearn.model_selection import train_test_split

from data import (
    load_dataset,
    validate_dataset
    )


# ==========================================
# CONFIGURATION
# ==========================================

MODEL_FOLDER = "models"

MODEL_PATH = os.path.join(
    MODEL_FOLDER,
    "health_model.keras"
)

FEATURES = [

    "Steps",
    "Sleep_Hours",
    "Water_Cups",
    "Activity_Minutes"

]

TARGET = "Demo_Index"


# ==========================================
# REPRODUCIBILITY
# ==========================================

np.random.seed(42)

tf.random.set_seed(42)


# ==========================================
# CREATE MODEL FOLDER
# ==========================================

def create_model_folder():

    os.makedirs(
        MODEL_FOLDER,
        exist_ok=True
    )


# ==========================================
# LOAD AND PREPARE DATA
# ==========================================

def prepare_data():

    df = load_dataset()

    validate_dataset(df)

    X = df[FEATURES].values.astype(
        "float32"
    )

    y = df[TARGET].values.astype(
        "float32"
    )

    # Split dataset into training
    # and testing portions

    X_train, X_test, y_train, y_test = (

        train_test_split(

            X,
            y,

            test_size=0.20,

            random_state=42

        )

    )

    return (
        X_train,
        X_test,
        y_train,
        y_test
    )


# ==========================================
# BUILD NEURAL NETWORK
# ==========================================

def build_model(X_train):

    normalizer = (
        tf.keras.layers.Normalization()
    )

    normalizer.adapt(X_train)

    model = tf.keras.Sequential([

        tf.keras.Input(shape=(4,)),

        normalizer,

        tf.keras.layers.Dense(
            64,
            activation="relu"
        ),

        tf.keras.layers.Dropout(0.15),

        tf.keras.layers.Dense(
            32,
            activation="relu"
        ),

        tf.keras.layers.Dense(
            16,
            activation="relu"
        ),

        tf.keras.layers.Dense(
            1,
            activation="linear"
        )

    ])

    model.compile(

        optimizer=tf.keras.optimizers.Adam(
            learning_rate=0.001
        ),

        loss="mean_squared_error",

        metrics=[
            "mean_absolute_error"
        ]

    )

    return model


# ==========================================
# TRAIN MODEL
# ==========================================

def train_model():

    create_model_folder()

    print("\nLoading dataset...")

    (
        X_train,
        X_test,
        y_train,
        y_test
    ) = prepare_data()

    print("\nBuilding neural network...")

    model = build_model(X_train)

    print("\nStarting model training...")

    early_stop = tf.keras.callbacks.EarlyStopping(

        monitor="val_loss",

        patience=8,

        restore_best_weights=True

    )

    history = model.fit(

        X_train,
        y_train,

        epochs=60,

        batch_size=32,

        validation_split=0.20,

        callbacks=[early_stop],

        verbose=1

    )

    # Evaluate model

    print("\nEvaluating model...")

    loss, mae = model.evaluate(

        X_test,
        y_test,

        verbose=0

    )

    print("\n========== MODEL RESULTS ==========")

    print(
        "Test Loss:",
        round(float(loss), 3)
    )

    print(
        "Test MAE:",
        round(float(mae), 3)
    )

    # Save model

    model.save(MODEL_PATH)

    print("\nModel saved successfully!")

    # Save training history

    history_df = pd.DataFrame(
        history.history
    )

    history_df.to_csv(
        "data/training_history.csv",
        index=False
    )

    return model, history


# ==========================================
# LOAD TRAINED MODEL
# ==========================================

def load_trained_model():

    if not os.path.exists(MODEL_PATH):

        raise FileNotFoundError(
            "Train the model first using python model.py"
        )

    return tf.keras.models.load_model(
        MODEL_PATH
    )


# ==========================================
# MAKE PREDICTION
# ==========================================

def predict_demo_index(
    steps,
    sleep,
    water,
    activity
):

    model = load_trained_model()

    sample = np.array([[

        steps,
        sleep,
        water,
        activity

    ]], dtype="float32")

    prediction = model.predict(

        sample,

        verbose=0

    )

    return float(
        np.clip(prediction[0][0], 0, 100)
    )


# ==========================================
# MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    import pandas as pd

    trained_model, history = train_model()

    result = predict_demo_index(

        steps=6000,

        sleep=8,

        water=6,

        activity=30

    )

    print(
        "\nIllustrative demonstration index:",
        round(result, 2)
    )
