import pandas as pd
from cleaning import load_orders, DATE_COLS


import pandas as pd
from cleaning import load_orders, DATE_COLS


def test_load_orders_converts_dates(tmp_path):
    # เตรียมข้อมูลปลอมเล็ก ๆ 2 แถว (ไม่พึ่งไฟล์จริงใน Downloads)
    fake = pd.DataFrame({
        "order_id": ["a", "b"],
        "order_status": ["delivered", "canceled"],
        "order_purchase_timestamp": ["2017-10-02 10:56:33", "2018-07-24 20:41:37"],
        "order_approved_at": ["2017-10-02 11:07:15", None],
        "order_delivered_carrier_date": ["2017-10-04 19:55:00", None],
        "order_delivered_customer_date": ["2017-10-10 21:25:13", None],
        "order_estimated_delivery_date": ["2017-10-18 00:00:00", "2018-08-13 00:00:00"],
    })
    path = tmp_path / "orders.csv"
    fake.to_csv(path, index=False)

    # เรียกฟังก์ชันที่จะทดสอบ
    result = load_orders(path)

    # ตรวจทุกคอลัมน์วันที่ต้องเป็นชนิด datetime
    for col in DATE_COLS:
        assert pd.api.types.is_datetime64_any_dtype(result[col])