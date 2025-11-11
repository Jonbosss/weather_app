import tkinter as tk
from tkinter import *
from PIL import ImageTk, Image
import requests
import json


root = tk.Tk()
root.title('Weather App')
root.geometry('400x40')
root.configure(background='green')

# https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=93065&distance=15&API_KEY=7FD5BE44-4A79-4238-8492-D28A2A38EBB9


try:
    api_request = requests.get(
        "https://www.airnowapi.org/aq/observation/zipCode/current/?format=application/json&zipCode=93065&distance=15&API_KEY=7FD5BE44-4A79-4238-8492-D28A2A38EBB9")
    api = json.loads(api_request.content)
    city = api[0]['ReportingArea']
    quality = api[0]['AQI']
    category = api[0]['Category']['Name']
except Exception as e:
    api = "Error..."

myLabel = Label(root, text=city + " Air Quality " +
                str(quality) + " " + category, font=("Helvetica", 20), background='green')
myLabel.pack()

root.mainloop()
