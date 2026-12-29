# Food Delivery Time Prediction

## About the Project

This project is about predicting the time required to deliver a food order using Machine Learning.

Delivery time may depend on different factors such as food preparation time, distance, traffic, weather and the number of active orders nearby.

In this project, we trained different Machine Learning models and selected the best-performing model to predict delivery time.

## Dataset

The dataset contains 5,000 records.

**Target column:** `delivery_time_min`

**Input features:**
- Preparation time
- Distance
- Traffic
- Weather
- Active orders nearby
- Order hour

Note: This project uses a synthetic dataset provided for learning and practice. It does not contain actual food delivery records.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Gradio
- Google Colab

## Machine Learning Models Used

We trained and compared the following models:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. K-Nearest Neighbors Regressor

## Model Evaluation

We used MAE, RMSE and R² Score to compare the models.

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 3.07 | 3.86 | 0.9545 |
| Random Forest | 3.67 | 4.67 | 0.9334 |
| KNN | 4.24 | 5.36 | 0.9125 |
| Decision Tree | 5.42 | 6.88 | 0.8556 |

Linear Regression gave the best results among the four models.

## Application

We created a simple interface using Gradio.

Users can enter:
- Preparation time
- Distance
- Traffic condition
- Weather condition
- Active orders nearby
- Order hour

The application predicts the estimated delivery time in minutes.

## Project Files

- `06_food_delivery_time.csv` – Dataset
- `Food_Delivery_Time_Prediction.ipynb` – Notebook containing the project work
- `food_delivery_time_prediction.py` – Python code
- `food_delivery_model.pkl` – Saved model
- `requirements.txt` – Required libraries

## How to Run

Install the required libraries:

`pip install -r requirements.txt`

Run the Python file:

`python food_delivery_time_prediction.py`

## Contributors

- Your GitHub username
- Your friend's GitHub username

## Conclusion

Through this project, we learned how to explore a dataset, preprocess data, train different regression models, compare their performance and build a simple application to predict food delivery time.

## Note

The predictions are only estimates based on synthetic data. They are not guaranteed delivery times.
## Application Screenshots

### Test 1 – 5 km Distance
![Test 1](test_1.png)

### Test 2 – 8 km Distance
![Test 2](test_2.png)

