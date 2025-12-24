# 🏡 House Price Prediction (Machine Learning Project)

This project predicts **California housing prices** using real-world data from the `fetch_california_housing` dataset (Scikit-learn).

It is the first project in my Machine Learning portfolio, designed to demonstrate:

- Data loading & preparation
- Exploratory Data Analysis (EDA)
- Regression model training
- Model evaluation using industry-standard metrics

---

## 📂 Project Structure

---

## 🔍 1. Data Loading

Loads the California housing dataset and converts it into a Pandas DataFrame.

- Retrieves features such as median income, house age, population, latitude, longitude, etc.
- Adds the target value (**HousePrice**) as a column.
- Prints the first rows for inspection.

---

## 📊 2. Exploratory Data Analysis (EDA)

Performed visual and statistical analysis:

- Dataset overview (`info()`, `describe()`)
- Distribution of house prices
- Scatter plot: **Median Income vs House Price**
- Correlation heatmap of all features

These steps help understand which features influence housing price.

---

## 🤖 3. Model Training

Trained a **Linear Regression** model using Scikit-learn:

- Split data into training and test sets
- Fitted the regression model
- Saved the trained model object

This represents a baseline model for price prediction.

---

## 📈 4. Model Evaluation

Evaluated performance using:

- **MAE (Mean Absolute Error):** ~0.53
- **RMSE (Root Mean Squared Error):** ~0.74
- **R² Score:** ~0.57

These metrics indicate the model captures a significant portion of the price variance.

---

## 🧠 Skills Demonstrated

- Python data analysis
- Pandas & NumPy
- Matplotlib & Seaborn visualizations
- Regression modeling
- Train/test splitting
- Evaluation metrics (MAE, RMSE, R²)
- Clean project structuring
- Using virtual environments

---

## ▶️ How to Run the Project

**1. Clone the repo**
git clone https://github.com/YOUR-USERNAME/house-price-prediction.git

**2. Create and activate a virtual environment**
python -m venv .venv
..venv\Scripts\activate

**3. Install dependencies**
pip install pandas scikit-learn seaborn matplotlib

**4. Run scripts**
python data_loading.py
python data_exploration.py
python model_training.py
python model_evaluation.py

---

## 🚀 Future Improvements

- Try advanced models (Random Forest, XGBoost)
- Add feature engineering
- Deploy model using Streamlit
- Hyperparameter tuning

---

## 💛 Author

Created as part of my Machine Learning study journey.  
More ML projects coming soon!
