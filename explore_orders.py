import pandas as pd
from pathlib import Path

data = Path.home()/ "Downloads"/ "olist-data"
orders = pd.read_csv(data/"olist_orders_dataset.csv")

print(orders.shape)
print(orders.head())