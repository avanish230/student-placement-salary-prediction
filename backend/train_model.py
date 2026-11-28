import pandas as pd
import numpy as np
import os
from sklearn.preprocessing import OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.linear_model import LogisticRegression, LinearRegression
from sklearn.compose import TransformedTargetRegressor
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, mean_absolute_error, mean_squared_error, r2_score
from sklearn.dummy import DummyRegressor
import joblib



# Dataset folder path
dataset_path = "dataset"

# Find CSV file
csv_files = [
    file for file in os.listdir(dataset_path)
    if file.endswith(".csv")
]

if not csv_files:
    print("No CSV file found!")
else:
    file_path = os.path.join(dataset_path, csv_files[0])

    # Load dataset
    df = pd.read_csv(file_path)

    print("\n--- Dataset Loaded Successfully ---")

    # First 5 records
    print("\nFirst 5 Rows:")
    print(df.head())

    # Dataset information
    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    # Missing values
    print("\nMissing Values:")
    print(df.isnull().sum())

    # Statistical information
    print("\nDataset Description:")
    print(df.describe())

    print("\n--- Data Types ---")
    print(df.dtypes)

    print("\n--- Duplicate Records ---")
    print(df.duplicated().sum())

    print("\n--- Placement Status ---")
    print(df["status"].value_counts())

    print("\n--- Salary Information ---")
    print(df["salary"].describe())
    
    # Remove unnecessary column
    df = df.drop(columns=["sl_no"])

    # Logistic Regression dataset
    placement_df = df.drop(columns=["salary"])

    # Linear Regression dataset
    salary_df = df[df["status"] == "Placed"].copy()
    salary_df = salary_df.drop(columns=["status"])

    print("\n--- Placement Dataset ---")
    print(placement_df.shape)

    print("\n--- Salary Dataset ---")
    print(salary_df.shape)

    print("\n--- Categorical Columns ---")
    print(placement_df.select_dtypes(include="object").columns)

    print("\n--- Categorical Values ---")
    for column in placement_df.select_dtypes(include="object").columns:
        print(column, ":", placement_df[column].unique())

    # Select categorical columns
    categorical_columns = placement_df.select_dtypes(
        include="object"
    ).columns.tolist()

    print("\nCategorical Columns:")
    print(categorical_columns)

    # Create encoder
    encoder = OneHotEncoder(
        handle_unknown="ignore",
        sparse_output=False
    )

    # Encode categorical features (excluding target)
    X = placement_df.drop(columns=["status"])

    categorical_features = X.select_dtypes(
        include="object"
    )

    encoded_data = encoder.fit_transform(categorical_features)

    print("\nOriginal Categorical Shape:")
    print(categorical_features.shape)

    print("\nEncoded Shape:")
    print(encoded_data.shape)

    print("\nEncoded Column Names:")
    print(encoder.get_feature_names_out())

    # Input features
    X = placement_df.drop(columns=["status"])

    # Target variable
    y = placement_df["status"]

    # Split categorical and numerical columns
    categorical_columns = X.select_dtypes(
        include="object"
    ).columns.tolist()

    numerical_columns = X.select_dtypes(
        include="number"
    ).columns.tolist()

    # Split dataset
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    print("\n--- Logistic Regression Split ---")
    print("X_train:", X_train.shape)
    print("X_test:", X_test.shape)
    print("y_train:", y_train.shape)
    print("y_test:", y_test.shape)

    print("\nTraining Placement Distribution:")
    print(y_train.value_counts())
    
    
    # Preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numerical_columns),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_columns)
        ]
    )

    # Create Logistic Regression Pipeline
    logistic_model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", LogisticRegression(max_iter=1000))
    ])

    # Train model
    logistic_model.fit(X_train, y_train)

    print("\n--- Logistic Regression Model Trained ---")

    # Predictions
    y_pred = logistic_model.predict(X_test)

    print("\nActual Values:")
    print(y_test.values)

    print("\nPredicted Values:")
    print(y_pred)

    # Accuracy
    accuracy = accuracy_score(y_test, y_pred)

    print("\nModel Accuracy:", accuracy * 100, "%")

    # Classification Report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred))

    # Confusion Matrix
    print("\nConfusion Matrix:")
    print(confusion_matrix(y_test, y_pred))

    # Salary prediction input features
    X_salary = salary_df.drop(columns=["salary"])

    # Target variable
    y_salary = salary_df["salary"]

    print("\n--- Salary Prediction Dataset ---")
    print("X shape:", X_salary.shape)
    print("y shape:", y_salary.shape)

    print("\nSalary Statistics:")
    print(y_salary.describe())
    
    X_train_salary, X_test_salary, y_train_salary, y_test_salary = train_test_split(
    X_salary,
    y_salary,
    test_size=0.2,
    random_state=42
    )

    print("\n--- Salary Train Test Split ---")
    print("X_train:", X_train_salary.shape)
    print("X_test:", X_test_salary.shape)
    print("y_train:", y_train_salary.shape)
    print("y_test:", y_test_salary.shape)
    
    # Identify columns
    salary_categorical = X_salary.select_dtypes(
        include="object"
    ).columns.tolist()

    salary_numerical = X_salary.select_dtypes(
        include="number"
    ).columns.tolist()

    # Preprocessor
    salary_preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), salary_numerical),
            ("cat", OneHotEncoder(handle_unknown="ignore"), salary_categorical)
        ]
    )

    salary_model = Pipeline([
        ("preprocessor", salary_preprocessor),
        ("regressor", LinearRegression())
    ])

    salary_model.fit(X_train_salary, y_train_salary)

    print("\nLinear Regression Model Trained Successfully!")

    y_salary_pred = salary_model.predict(X_test_salary)

    print("\nActual Salary:")
    print(y_test_salary.values[:10])

    print("\nPredicted Salary:")
    print(y_salary_pred[:10])

    mae = mean_absolute_error(y_test_salary, y_salary_pred)

    mse = mean_squared_error(y_test_salary, y_salary_pred)

    rmse = np.sqrt(mse)

    r2 = r2_score(y_test_salary, y_salary_pred)

    print("\n--- Linear Regression Evaluation ---")
    print("MAE:", mae)
    print("MSE:", mse)
    print("RMSE:", rmse)
    print("R2 Score:", r2)

    # Create log transformed model

    log_salary_model = TransformedTargetRegressor(
        regressor=salary_model,
        func=np.log1p,
        inverse_func=np.expm1
    )

    # Train model
    log_salary_model.fit(
        X_train_salary,
        y_train_salary
    )

    # Predictions
    log_predictions = log_salary_model.predict(
        X_test_salary
    )

    # Evaluation
    log_mse = mean_squared_error(
        y_test_salary,
        log_predictions
    )
    
    log_rmse = np.sqrt(log_mse)
    
    log_r2 = r2_score(
        y_test_salary,
        log_predictions
    )

    print("\n--- Log Transformation Results ---")
    print("MAE:", log_mse)
    print("RMSE:", log_rmse)
    print("R2 Score:", log_r2)

    # Debug predictions and metrics

    print("\n--- Debugging Log Model ---")

    print("Actual Salary:")
    print(y_test_salary.values[:10])

    print("\nPredicted Salary:")
    print(log_predictions[:10])

    print("\nPrediction Min:", np.min(log_predictions))
    print("Prediction Max:", np.max(log_predictions))

    # Recalculate metrics
    actual = np.asarray(y_test_salary).ravel()
    predicted = np.asarray(log_predictions).ravel()

    check_mae = mean_absolute_error(actual, predicted)
    check_mse = mean_squared_error(actual, predicted)
    check_rmse = np.sqrt(check_mse)
    check_r2 = r2_score(actual, predicted)

    print("\n--- Verified Metrics ---")
    print("MAE:", check_mae)
    print("RMSE:", check_rmse)
    print("R2:", check_r2)

    print("\nMAE <= RMSE:", check_mae <= check_rmse)
    
    dummy_model = DummyRegressor(strategy="mean")
    
    dummy_model.fit(X_train_salary, y_train_salary)

    dummy_predictions = dummy_model.predict(X_test_salary)
    
    dummy_mae = mean_absolute_error(y_test_salary, dummy_predictions)

    dummy_rmse = np.sqrt(
        mean_squared_error(y_test_salary, dummy_predictions)
    )

    dummy_r2 = r2_score(y_test_salary, dummy_predictions)

    print("\n--- Dummy Regressor Results ---")
    print("MAE:", dummy_mae)
    print("RMSE:", dummy_rmse)
    print("R2 Score:", dummy_r2)
    
    
    print("\n--- Salary Correlation ---")

    correlation = salary_df.corr(numeric_only=True)

    print(correlation["salary"].sort_values(ascending=False))
    
    print("\n--- Salary by Specialisation ---")
    print(salary_df.groupby("specialisation")["salary"].mean())
    print("\n--- Salary by Work Experience ---")

    print(salary_df.groupby("workex")["salary"].mean())
    
    print("\n--- Salary by Gender ---")

    print(salary_df.groupby("gender")["salary"].mean())
    
    print("\n--- Salary by HSC Stream ---")

    print(salary_df.groupby("hsc_s")["salary"].mean())
    print("\n--- Salary by Degree Type ---")

    print(salary_df.groupby("degree_t")["salary"].mean())
    
    model_path = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "models"
    )

    os.makedirs(model_path, exist_ok=True)
    
    joblib.dump(
        logistic_model,
        os.path.join(model_path, "placement_model.pkl")
    )
    
    joblib.dump(
        log_salary_model,
        os.path.join(model_path, "salary_model.pkl")
    )