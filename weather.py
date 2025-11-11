import tkinter as tk
from tkinter import *
import json
import requests

root = tk.Tk()
root.title('Weather App')
root.geometry('400x40')

# https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=93065&distance=15&API_KEY=7FD5BE44-4A79-4238-8492-D28A2A38EBB9


try:
    api_request = requests.get(
        "https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=93065&distance=15&API_KEY=7FD5BE44-4A79-4238-8492-D28A2A38EBB9")
    api = json.loads(api_request.content)
    city = api[0]['ReportingArea']
    quality = api[0]['AQI']
    category = api[0]['Category']['Name']

    if category == "Good":
        weather_color = "#00cc00"
    elif category == "Moderate":
        weather_color = "#FFFF00"
    elif category == "Unhealthy for Sensitive Groups":
        weather_color = "#ff9900"
    elif category == "Unhealthy":
        weather_color = "#FF0000"
    elif category == "Very Unhealthy":
        weather_color = "#990066"
    elif category == "Hazardous":
        weather_color = "#660000"

    root.configure(background=weather_color)

    myLabel = Label(root, text=city + " Air Quality " +
                    str(quality) + " " + category, font=("Helvetica", 20), background=weather_color)
    myLabel.pack()

except Exception as e:
    api = "Error..."


root.mainloop()
