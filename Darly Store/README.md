# 📊 Store Sales Forecasting Project

## 🚀 Overview
This project analyzes and forecasts daily store sales using **Python and Machine Learning (XGBoost)**.  
It transforms raw transaction data into **actionable insights and future predictions** to help improve business decisions.

---

## 📅 Project Duration
June 9 – July 9 (1 Month)

---

## 🧰 Tools & Technologies
- 🐍 Python  
- 📊 Pandas  
- 🤖 XGBoost Regressor  
- 📈 Matplotlib  
- 📉 Power BI  

---

## 📂 Dataset
The dataset (`cleaned_data.csv`) includes:
- Date  
- Sales  
- Product details  
- Quantity  

---

## ⚙️ Data Processing
- Converted date column to datetime format  
- Aggregated daily total sales  
- Created lag features (**lag1, lag2, lag7**)  
- Extracted day of the week  

---

## 🤖 Model Used
**XGBoost Regressor**
- n_estimators = 100  
- max_depth = 3  
- learning_rate = 0.1  

---

## 🔍 Methodology
1. Prepare and clean dataset  
2. Feature engineering (lag + time features)  
3. Train-test split  
4. Train model on historical data  
5. Predict next 7 days  
6. Generate 30-day forecast  

---

## 📈 Forecast Result
- 📅 Model predicts future sales trends  
- 💰 Estimated future sales: ** 100**  
- 📊 Captures seasonal and daily patterns  

---

## 📊 Model Evaluation
- Model evaluated using test data (7-day prediction)  
- Compared:
  - Actual vs Predicted values  
- 📉 Good alignment indicates the model learned sales patterns  

*(Tip: You can improve this by adding RMSE / MAE metrics)*

---

## 💡 Key Insights
- Sales depend on previous days (lag features)  
- Time-based patterns improve predictions  
- Forecasting helps inventory planning  

---

## 📸 Visualization
- Line chart: Actual vs Predicted Sales  
- Forecast graph for next 30 days  

---

## 📌 Future Improvements
- Add external features (holidays, promos, weather)  
- Hyperparameter tuning  
- Deploy as dashboard or web app  

---

## ✨ Author
This project was created as a **real-world case study** to apply data analysis and machine learning in a small business setting.

--- 

#DataAnalytics #MachineLearning #Python #PowerBI
