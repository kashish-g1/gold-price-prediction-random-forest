import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn import metrics

gold_data = pd.read_csv('/Users/vanshsaxena/Documents/Machine Learning Models/Gold Price Prediction/data/gld_price_data.csv')

gold_data.isnull().sum()

"""### SPLITTING THE DATA INTO TRAINING AND TESTING"""

X = gold_data.drop(['Date', 'GLD'],axis=1)
Y = gold_data['GLD']

X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size = 0.2, random_state=2)

"""###Model Training:
RANDOM FOREST REGRESSOR
"""

regressor = RandomForestRegressor(n_estimators=100)


regressor.fit(X_train, Y_train)


print("\nEnter values for the following features to predict Gold Price:\n")

user_input = []
for feature in X.columns:
    value = float(input(f"Enter {feature}: "))
    user_input.append(value)

user_input_array = np.array(user_input).reshape(1, -1)

predicted_gold_price = regressor.predict(user_input_array)

print("\nPredicted Gold Price (GLD):", predicted_gold_price[0])

"""### MODEL EVALUATION"""

test_data_prediction = regressor.predict(X_test)

#print(test_data_prediction)

# R SQUARED ERROR
error_score = metrics.r2_score(Y_test, test_data_prediction)
#print("R squared error: ", error_score)
