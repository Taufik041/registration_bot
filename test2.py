
 
# import requests

# url = "https://serviceonline.gov.in/configure/foreignHostAuth"

# payload = {}
# headers = {
#   'client_id': '822123',
#   'uid': 'j123kar@gmail.com',
#   'usecret': '312fb5609823b09a83660c84e9ede856afdc7b95871e98c1230b3ecce67a917d',
#   'auth_key': 'Test@123',
#   'Cookie': 'JSESSIONID=C5E8A16DE621310574677A2121EA8AED'
# }

# response = requests.request("POST", url, headers=headers, data=payload)

# print(response.text)

# print(int(12.02))


import requests

URL = "http://localhost:8080/"

# response = requests.get(URL)
# print(response.text)

response2 = requests.post(URL, json={'input': 'hiiii'})
print(response2.text)