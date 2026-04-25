Gold Price Prediction using Machine Learning

This project implements a Gold Price Prediction system using a Random Forest Regressor.
The model is trained on historical financial data and predicts the GLD (Gold ETF price) based on multiple economic indicators.
The project also supports real-time user input from the terminal for custom predictions.

⸻

📌 Project Overview

Gold price prediction is a popular regression problem in financial machine learning.
In this project:
	•	Historical gold and financial market data is analyzed
	•	A Random Forest Regressor is trained to learn complex patterns
	•	The trained model predicts gold prices for:
	•	Test dataset (for evaluation)
	•	User-provided inputs (interactive prediction)

⸻

📂 Dataset Information
	•	Dataset Name: gld_price_data.csv
	•	Target Variable: GLD (Gold Price)
	•	Features Used:
	•	SPX (S&P 500 Index)
	•	USO (United States Oil Fund)
	•	SLV (Silver ETF)
	•	EUR/USD (Euro to Dollar Exchange Rate)
	•	Dropped Columns:
	•	Date (not useful for regression)

⸻

🛠️ Technologies & Libraries Used
	•	Python 3
    	•	NumPy
	•	Pandas
	•	Matplotlib
	•	Seaborn
	•	Scikit-learn

⸻

⚙️ Project Workflow
	1.	Load and explore the dataset
	2.	Handle missing values (if any)
	3.	Separate features and target variable
	4.	Split data into training and testing sets
	5.	Train the Random Forest Regressor
	6.	Take user input from terminal
	7.	Predict gold price based on user input
	8.	Evaluate model using R² score

⸻

🤖 Machine Learning Model

Random Forest Regressor
	•	Ensemble-based regression algorithm
	•	Handles non-linear relationships effectively
	•	Reduces overfitting using multiple decision trees

Model Parameters:
	•	n_estimators = 100
	•	random_state = 2

⸻

🧮 Model Evaluation
	•	Metric Used: R² Score (Coefficient of Determination)
	•	Evaluates how well the model predicts gold prices on unseen data

⸻

⌨️ User Input Prediction (Interactive)

After training, the program asks the user to enter values for each feature:
Enter SPX:
Enter USO:
Enter SLV:
Enter EUR/USD:

The model then outputs:
Predicted Gold Price (GLD): <predicted_value>

This makes the project suitable for:
	•	Live demos
	•	College practicals
	•	Viva examinations
	•	Resume projects

⸻

▶️ How to Run the Project

1️⃣ Clone the Repository
git clone <repository-url>

2️⃣ Navigate to the Project Directory
cd Gold-Price-Prediction

3️⃣ Install Required Libraries
pip install numpy pandas matplotlib seaborn scikit-learn

4️⃣ Run the Model
python model/gold_price_prediction.py


⸻

📊 Output
	•	Predicted gold price based on user input
	•	R² score for model accuracy (optional print)
	•	Well-trained regression model

⸻

🎯 Use Cases
	•	Financial market analysis
	•	Commodity price forecasting
	•	Machine learning academic projects
	•	Regression model demonstrations

⸻

📜 License

This project is open-source and intended for educational and learning purposes only.

⸻

✨ Author

Vansh Saxena
Student | Machine Learning Enthusiast
