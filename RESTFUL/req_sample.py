import requests

#URL to fetch data
url = 'https://www.googleapis.com/books/v1/volumes?q=isbn:9781451648546'

#sending get request
response = requests.get(url)

#checking the status code of the response
check_status = response.status_code
print(f"Status Code: {check_status}")

#checking the content of the response
data = response.json()
print("Data fetched successfully:")
print(data) 


data = response.text
