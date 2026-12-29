# Data Dictionary

This file explains the columns used in the Food Delivery Time Prediction dataset.

| Column Name | Description |
|---|---|
| order_id | Unique ID for each food order |
| preparation_time_min | Time taken to prepare the food in minutes |
| distance_km | Distance to deliver the order in kilometres |
| traffic | Traffic condition (low, medium or high) |
| weather | Weather condition (clear, rain or windy) |
| active_orders_nearby | Number of active orders nearby |
| order_hour | Hour when the order was placed |
| delivery_time_min | Total delivery time in minutes (target column) |

## Dataset Details

- Total records: 5,000
- Total columns: 8
- Target column: `delivery_time_min`
- Problem type: Regression

**Note:** The dataset is synthetic and is used for learning and project practice.
