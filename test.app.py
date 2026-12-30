import requests

respones=requests.post(
    "http://127.0.0.1:5000/predict",
    json={"reviews":"Bad terrible product!"},
)



print(respones.status_code)  #200 means it worked
print(respones.json())       #{"prediction":"positive"}