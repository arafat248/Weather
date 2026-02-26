import requests
from django.shortcuts import render

# Create your views here.
def home(request):
    weather = None
    city = request.GET.get('city')

    if city:
        api_key = "5b239dcb0cd824302598caa33f1b835a"
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        response = requests.get(url)
        weather_data = response.json()
    
    return render(request, "home.html", {"weather": weather_data})