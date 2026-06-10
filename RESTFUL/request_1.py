import requests

#URL to fetch data
url = 'https://jsonplaceholder.typicode.com/posts/1'

#sending get request
response = requests.get(url)

#checking the status code of the response
check_status = response.status_code
print(f"Status Code: {check_status}")

#checking the content of the response
if check_status == 200:
    data = response.json()
    print("Data fetched successfully:")
    print(data) 

#printing specific fields from the data
    print(f"Title: {data['title']}")

    