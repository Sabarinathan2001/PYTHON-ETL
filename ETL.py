
from api_service import get_users
from transform import transform
from loan_data import load

data = get_users()

df = transform(data)

load(df)

print("Data Loaded Successfully")