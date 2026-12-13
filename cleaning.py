import pandas as pd

# คอลัมน์ที่เป็นวันที่ในตาราง orders
DATE_COLS = [
    "order_purchase_timestamp",
    "order_approved_at",
    "order_delivered_carrier_date",
    "order_delivered_customer_date",
    "order_estimated_delivery_date",
]


def load_orders(path):
    #อ่านไฟล์ orders แปลงคอลัมน์วันที่เป็นdatetime
    orders = pd.read_csv(path)
    for col in DATE_COLS:
        orders[col] = pd.to_datetime(orders[col])
    return orders