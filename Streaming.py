# streaming data practice
from datetime import datetime
import time
from dotenv import load_dotenv
import os 
import requests


load_dotenv()
API_URL = os.getenv("url")

def get_weather():
   
   try:
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    data = response.json()
   # results = json.dumps(data, indent=2)
    return data
    
   except Exception as e:
    print(f"Error Requesting Weather Map: {e}")
    return None
   


  

def extract_weather(max_events):
    print("Extracting incoming data...\n")

    events = []
        
    try:
        
        for i in range(max_events):
            raw = get_weather()
            if raw is None:
                continue
            
            
            data = {
                "id": raw["weather"][0]["id"],
                "temperature": raw["main"]["temp"],
                "pressure": raw["main"]["pressure"],
                "humidity": raw["main"]["humidity"],
                "datetime": datetime.now().timestamp()
            }
            
            print(data)  
            events.append(data)
            interval = 30 * 60
            time.sleep(interval)
            
            
        
            
    except Exception as e:
        print(f"Error extracting weather data: {e}")
        
    
    return events




if __name__ == "__main__":
    extract_weather(max_events=100)