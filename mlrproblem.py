import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def main():

    data = {
        'Y': [35, 10, 9, 30, 20, 23, 20, 0, 29, 4,
              18, 14, 32, 6, 8, 37, 25, 15, 30, 10],

        'X1': [8.4, 2, 3.5, 10.4, 6.5, 6.2, 12.4, 7, 8.8, 3,
               6, 5.5, 9, 1.1, 2.1, 10, 7, 5, 9.3, 4.4],

        'X2': [8, 6.5, 6.2, 5, 6.5, 7.3, 6.4, 8, 6.1, 5.4,
               7.3, 6.6, 6.5, 5.8, 7.1, 8.3, 5.5, 6, 7, 4.5],

        'X3': [1, 8.5, 6.5, 1.5, 7.5, 4.8, 4, 10, 3, 11,
               4.5, 5.5, 2.5, 7, 9, 2, 3, 4.5, 3, 7]
    }

    df = pd.DataFrame(data)

    print("DATASET:")
    print(df)

    X = df[['X1', 'X2', 'X3']]
    Y = df['Y']

    model = LinearRegression()
    model.fit(X, Y)

    print("\nINTERCEPT:")
    print(model.intercept_)

    print("\nCOEFFICIENTS:")
    print(model.coef_)

    print("\nREGRESSION EQUATION:")
    print(f"Y = {model.intercept_:.4f} "
          f"+ ({model.coef_[0]:.4f} * X1) "
          f"+ ({model.coef_[1]:.4f} * X2) "
          f"+ ({model.coef_[2]:.4f} * X3)")

    predictions = model.predict(X)

    print("\nACTUAL VALUES:")
    print(Y.values)

    print("\nPREDICTED VALUES:")
    print(predictions)

    mse = mean_squared_error(Y, predictions)
    r2 = r2_score(Y, predictions)

    print("\nMEAN SQUARED ERROR:", mse)
    print("R2 SCORE:", r2)

    plt.figure(figsize=(8, 5))
    plt.scatter(Y, predictions)
    plt.xlabel("Actual Values")
    plt.ylabel("Predicted Values")
    plt.title("Multiple Linear Regression")
    plt.grid()
    plt.show()

    plt.figure(figsize=(8, 5))
    plt.plot(Y.values, label="Actual Values", marker='o')
    plt.plot(predictions, label="Predicted Values", marker='x')
    plt.xlabel("Data Points")
    plt.ylabel("Y Values")
    plt.title("Actual vs Predicted")
    plt.legend()
    plt.grid()
    plt.show()


if __name__ == "__main__":
    main()
