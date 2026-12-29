
import pandas as pd
import joblib
import gradio as gr

saved_data = joblib.load("food_delivery_model.pkl")

preprocessor = saved_data["preprocessor"]
model = saved_data["model"]


def predict_delivery_time(preparation_time, distance, traffic, weather,
                          active_orders, order_hour):

    new_order = pd.DataFrame({
        "preparation_time_min": [preparation_time],
        "distance_km": [distance],
        "traffic": [traffic],
        "weather": [weather],
        "active_orders_nearby": [active_orders],
        "order_hour": [order_hour]
    })

    processed_order = preprocessor.transform(new_order)
    prediction = model.predict(processed_order)

    return round(float(prediction[0]), 2)


app = gr.Interface(
    fn=predict_delivery_time,
    inputs=[
        gr.Number(label="Preparation Time (minutes)", value=15),
        gr.Number(label="Distance (km)", value=5),
        gr.Dropdown(["low", "medium", "high"], label="Traffic", value="medium"),
        gr.Dropdown(["clear", "rain", "windy"], label="Weather", value="clear"),
        gr.Number(label="Active Orders Nearby", value=10),
        gr.Slider(8, 23, step=1, label="Order Hour", value=14)
    ],
    outputs=gr.Number(label="Predicted Delivery Time (minutes)"),
    title="Food Delivery Time Prediction System",
    description="Enter order details to estimate delivery time."
)

if __name__ == "__main__":
    app.launch()
