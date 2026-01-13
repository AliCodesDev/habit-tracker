import requests
import os
from datetime import datetime

# Set your Pixela credentials as environment variables:
# export PIXELA_USERNAME="your_pixela_username"
# export PIXELA_TOKEN="your_pixela_token"

pixela_endpoint = 'https://pixe.la/v1/users'
USERNAME = os.environ.get("PIXELA_USERNAME")
TOKEN = os.environ.get("PIXELA_TOKEN")

today = datetime.now()
date_today = today.strftime('%Y%m%d')
print(date_today)

user_params = {
    'token': TOKEN,
    'username': USERNAME,
    "agreeTermsOfService": 'yes',
    "notMinor": 'yes',
}

# response = requests.post(url=pixela_endpoint, json=user_params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    'id': 'graph1',
    'name': "Qur'an reading graph",
    'unit': 'Min',
    "type": 'int',
    "color": 'shibafu',
}


headers = {
    "X-USER-TOKEN": TOKEN,
}
# response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
# print(response.text)

post_graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1"

request_body = {
    'date': date_today,
    'quantity': input("How many minutes did you spend with the Qur'an today? ")
}

response = requests.post(url=post_graph_endpoint, json=request_body, headers=headers)
print(response.text)

update_graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{date_today}"

update_body = {
    'quantity': "180"
}

# response = requests.put(url=update_graph_endpoint, json=update_body, headers=headers)
# print(response.text)

# response = requests.delete(url=update_graph_endpoint, headers=headers)
# print(response.text)

