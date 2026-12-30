# Food Delivery Time Prediction System

## 1. Introduction

Food delivery time depends on several factors, such as food preparation time, delivery distance, traffic, weather and the number of active orders.

This project uses Machine Learning to estimate the time required to deliver a food order based on these factors.

## 2. Objective

The main objectives of this project are:

- To study the factors affecting food delivery time.
- To train and compare different regression models.
- To identify the model that gives the best prediction results.
- To develop a simple application for predicting delivery time.

## 3. Dataset Description

The dataset contains 5,000 records and 8 columns.

The input features are:

- Preparation time
- Distance
- Traffic condition
- Weather condition
- Active orders nearby
- Order hour

The target column is `delivery_time_min`.

**Note:** The dataset is synthetic and is provided for learning and practice purposes.

## 4. Data Preprocessing

The following preprocessing steps were performed:

1. Checked the dataset for missing values and duplicate records.
2. Separated input features and the target column.
3. Removed `order_id` because it is only an identifier.
4. Divided the dataset into training and testing sets using an 80:20 ratio.
5. Applied StandardScaler to numerical features.
6. Applied OneHotEncoder to categorical features.

## 5. Machine Learning Models

Four regression algorithms were trained:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. K-Nearest Neighbors Regressor

## 6. Model Evaluation

The models were evaluated using MAE, RMSE and R² Score.

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Linear Regression | 3.07 | 3.86 | 0.9545 |
| Random Forest | 3.67 | 4.67 | 0.9334 |
| KNN | 4.24 | 5.36 | 0.9125 |
| Decision Tree | 5.42 | 6.88 | 0.8556 |

Linear Regression gave the best results among the four models based on the test dataset.

## 7. Final Testing
The selected model was retrained on all 4,000 training records.

Results on 1,000 unseen test records
- MAE: 3.07 minutes
- RMSE: 3.86minutes
- R²: 0.95

## 8. Application Development

A simple user interface was developed using Gradio.

The user can enter:

- Food preparation time
- Delivery distance
- Traffic condition
- Weather condition
- Number of active orders nearby
- Order hour

After entering these details, the application displays the predicted delivery time in minutes.

## 9. Testing

The application was tested with different input values.

For example:

- Preparation time: 15 minutes
- Distance: 5 km
- Traffic: Medium
- Weather: Clear
- Active orders nearby: 10
- Order hour: 15

The predicted delivery time was approximately **44.99 minutes**.

When the distance was increased to 8 km while keeping the other inputs unchanged, the predicted time was approximately **51.60 minutes**.

## 10. Limitations

- The project uses synthetic data rather than actual food delivery records.
- Predictions may not represent real-world delivery conditions.
- Unexpected traffic changes and other real-time factors are not considered.
- The model should be tested with real-world data before practical deployment.


## 11. Responsible Use and Privacy
Estimates are for guidance and are not guaranteed arrival
times. Real deployments would require privacy review,
monitoring and validation on real delivery records.


## 12. Conclusion

This project helped us understand how Machine Learning can be used for regression problems.

We explored the dataset, performed data preprocessing, trained four regression models and compared their performance. Linear Regression gave the best results among the models tested.

Finally, we developed a Gradio application that allows users to enter order details and view the estimated delivery time.
