import requests
from config import API_URL

def get_users():

    response = requests.get(API_URL)

    return response.json()