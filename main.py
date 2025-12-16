import requests
import streamlit as st
from PIL import Image
from send_email import send_email

api_key = "sULXfZeThJ0Xb8IsDoadmxzf2LnU7P4LaPqBEf8O"
url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"

response = requests.get(url)
data = response.json()

title = data["title"]
image_url = data["url"]
explanation = data["explanation"]

st.title("Astronomy of the Day")
st.image("img.png")
st.write(title)
st.write(image_url)
st.write(explanation)
st.success("An mail has been sent to your email address.")
send_email(message=data)