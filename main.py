import requests
from bs4 import BeautifulSoup
import time

URL = "https://www.citaconsular.es/es/hosteds/widgetdefault/2f21cd9c0d8aa26725bf8930e4691d645/bkt195382"

def revisar_citas():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "html.parser")
    
    if "No hay citas disponibles" in response.text:
        print("No hay citas disponibles.")
    else:
        print("¡Parece que hay citas! Revisa la web.")

if __name__ == "__main__":
    while True:
        revisar_citas()
        time.sleep(60)  # Espera 60 segundos antes de revisar otra vez
