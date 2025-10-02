import tkinter as tk
from PIL import Image, ImageTk
import requests
from io import BytesIO
import os
from datetime import datetime, timedelta
import random
from config import API_KEY

def set_apod_background(label, text_label):
    start_date = datetime(2015, 1, 1)  # Start date for random selection
    end_date = datetime.now()
    random_date = start_date + (end_date - start_date) * random.random()
    current_date = random_date.strftime("%Y-%m-%d")
    api_url = f"https://api.nasa.gov/planetary/apod?api_key={API_KEY}&date={current_date}"
    try:
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        print(f"API Response: {data}")  # Debug: Print response to console
        if data.get("media_type") == "image":
            img_url = data["url"]
            print(f"Attempting to fetch APOD image from: {img_url}")  # Debug
            img_response = requests.get(img_url, timeout=10)
            img_response.raise_for_status()
            img_data = img_response.content
            # Save image temporarily to debug
            temp_file = f"temp_apod_{current_date}.jpg"
            with open(temp_file, "wb") as f:
                f.write(img_data)
            img = Image.open(temp_file)
            print(f"Image opened successfully, format: {img.format}, size: {img.size}")  # Debug
            img.thumbnail((900, 700))
            try:
                photo = ImageTk.PhotoImage(img)
                print(f"PhotoImage created, height: {photo.height()}, width: {photo.width()}")  # Debug
                if photo.height() > 0 and photo.width() > 0:  # Verify PhotoImage is valid
                    label.config(image=photo)
                    label.image = photo  # Store reference directly on label
                    text_label.config(text=f"NASA Picture of day: {data.get('date', current_date)}")
                else:
                    raise ValueError("Invalid PhotoImage dimensions")
            except Exception as e:
                text_label.config(text=f"Error creating PhotoImage: {str(e)}")
                print(f"Error creating PhotoImage: {str(e)}")
            finally:
                if os.path.exists(temp_file):
                    os.remove(temp_file)
        else:
            text_label.config(text=f"No image available for {current_date}")
    except requests.RequestException as e:
        text_label.config(text=f"Error fetching APOD: {str(e)}")
        print(f"Error: {str(e)}")
    except Exception as e:
        text_label.config(text=f"Error processing APOD image: {str(e)}")
        print(f"Error processing APOD image: {str(e)}")

def set_moon_background(label, text_label):
    moon_url = "https://images-assets.nasa.gov/image/PIA00405/PIA00405~large.jpg"
    try:
        print(f"Attempting to fetch Moon image from: {moon_url}")  # Debug
        img_response = requests.get(moon_url, timeout=10)
        img_response.raise_for_status()
        img_data = img_response.content
        temp_file = "temp_moon.jpg"
        with open(temp_file, "wb") as f:
            f.write(img_data)
        img = Image.open(temp_file)
        print(f"Image opened successfully, format: {img.format}, size: {img.size}")  # Debug
        img.thumbnail((900, 700))
        try:
            photo = ImageTk.PhotoImage(img)
            print(f"PhotoImage created, height: {photo.height()}, width: {photo.width()}")  # Debug
            if photo.height() > 0 and photo.width() > 0:  # Verify PhotoImage is valid
                label.config(image=photo)
                label.image = photo  # Store reference directly on label
                text_label.config(text="NASA Moon Image")
            else:
                raise ValueError("Invalid PhotoImage dimensions")
        except Exception as e:
            text_label.config(text=f"Error creating PhotoImage: {str(e)}")
            print(f"Error creating PhotoImage: {str(e)}")
        finally:
            if os.path.exists(temp_file):
                os.remove(temp_file)
    except requests.RequestException as e:
        text_label.config(text=f"Error fetching Moon image: {str(e)}")
        print(f"Error: {str(e)}")
    except Exception as e:
        text_label.config(text=f"Error processing Moon image: {str(e)}")
        print(f"Error processing Moon image: {str(e)}")

def set_mars_background(label, text_label):
    mars_url = "https://mars.nasa.gov/msl-raw-images/msss/01000/mcam/1000ML0044631300305227E03_DXXX.jpg"
    try:
        print(f"Attempting to fetch Mars image from: {mars_url}")  # Debug
        img_response = requests.get(mars_url, timeout=10)
        img_response.raise_for_status()
        img_data = img_response.content
        temp_file = "temp_mars.jpg"
        with open(temp_file, "wb") as f:
            f.write(img_data)
        img = Image.open(temp_file)
        print(f"Image opened successfully, format: {img.format}, size: {img.size}")  # Debug
        img.thumbnail((900, 700))
        try:
            photo = ImageTk.PhotoImage(img)
            print(f"PhotoImage created, height: {photo.height()}, width: {photo.width()}")  # Debug
            if photo.height() > 0 and photo.width() > 0:  # Verify PhotoImage is valid
                label.config(image=photo)
                label.image = photo  # Store reference directly on label
                text_label.config(text="NASA Mars Image")
            else:
                raise ValueError("Invalid PhotoImage dimensions")
        except Exception as e:
            text_label.config(text=f"Error creating PhotoImage: {str(e)}")
            print(f"Error creating PhotoImage: {str(e)}")
        finally:
            if os.path.exists(temp_file):
                os.remove(temp_file)
    except requests.RequestException as e:
        text_label.config(text=f"Error fetching Mars image: {str(e)}")
        print(f"Error: {str(e)}")
    except Exception as e:
        text_label.config(text=f"Error processing Mars image: {str(e)}")
        print(f"Error processing Mars image: {str(e)}")