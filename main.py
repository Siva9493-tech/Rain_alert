import os
import requests
import twilio.rest as tr


WEATHER_KEY = os.getenv("WEATHER_KEY")
TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_TOKEN = os.getenv("TWILIO_TOKEN")
TWILIO_FROM = os.getenv("TWILIO_FROM")
TWILIO_TO = os.getenv("TWILIO_TO")
print("KEYS →", WEATHER_KEY, TWILIO_SID, TWILIO_TOKEN, TWILIO_FROM, TWILIO_TO)

parameters={
    "lat":45.579861,#16.306652,
    "lon":-0.546549,   #80.436539,
    "appid":WEATHER_KEY,
    "cnt":4,
}

acc_sid=TWILIO_SID
auth_token=TWILIO_TOKEN


response=requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
print(response)
weather_data=response.json()
will_rain=False
# for i in range(0,4):
#     if weather_data["list"][i]["weather"][0]["id"] < 700:
#         will_rain=True
for hour_data in weather_data["list"]:
    condition=hour_data["weather"][0]["id"]
    if int(condition)<700:
        will_rain=True
if will_rain:
    client=tr.Client(acc_sid,auth_token)
    message=client.messages \
            .create(
                body="Bring your Umbrella its gonna rain",
                from_=TWILIO_FROM,
                to=TWILIO_TO
    )



