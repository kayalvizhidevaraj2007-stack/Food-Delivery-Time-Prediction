
# Food Delivery Dataset — Data Dictionary

This file explains the columns used in the Food Delivery Time Prediction dataset.


**Dataset:** foodt_dataset.csv  
**Records:** 5,000

## Column Details

| Column | Data Type | Description | Role |
|---|---|---|---|
| order_id | Integer | Unique order number | Identifier |
| preparation_time_min | Decimal | Food preparation duration in minutes | Excluded from prediction |
| distance_km | Decimal | Delivery distance in kilometres | Input |
| traffic | Text | Traffic level: low, medium or high | Input |
| weather | Text | Weather condition: clear, rain or windy | Input |
| active_orders_nearby | Integer | Number of nearby active orders | Input |
| order_hour | Integer | Order hour in 24-hour format | Input |
| delivery_time_min | Decimal | Total delivery duration in minutes | Target |

## Data Quality

- Missing values: 0
- Duplicate rows: 0
- Records retained after cleaning: 5,000

## Prediction Assumptions

Inputs should be available when the order is placed.

Preparation time was excluded because its availability at order placement could not be confirmed.

## Limitations

The dataset is synthetic and does not represent a live food delivery network.

