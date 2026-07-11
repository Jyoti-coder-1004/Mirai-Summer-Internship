import requests
prompt = "Ronaldo winning the world cup, along with the portugal football" 

url=f"https://image.pollinations.ai/prompt/{prompt}"

print(f"Generating for: {prompt}")

response = requests.get(url)
print(response)

if response.status_code == 200:
    with open("GOAT.png", "wb") as file:
        file.write(response.content)
    print ("Success")
else:
    print ("ERROR")