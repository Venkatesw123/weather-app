from flask import Flask, render_template, request
from datetime import datetime
import requests

app = Flask(__name__)

# Your OpenWeatherMap API Key
API_KEY = "57caaddf19d55b2f4a315bc9a6d680c4"

# Current weather by city name
BASE_URL = "https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


@app.route('/', methods=['GET', 'POST'])
def index():
    weather = None
    error = None

    if request.method == 'POST':
        city = request.form['city'].strip()

        weather = get_weather_data(city)

        if weather is None:
            error = "City not found or API error."

    return render_template(
        'index.html',
        weather=weather,
        error=error
    )


def get_weather_data(city):
    try:
        url = BASE_URL.format(
            city=city,
            API_KEY=API_KEY
        )

        response = requests.get(url)
        data = response.json()

        print("URL:", url)
        print("Status Code:", response.status_code)
        print("Response:", data)

        if response.status_code != 200:
            return None

        weather_info = {
            'city': data['name'],
            'country': data['sys']['country'],

            'temperature': round(data['main']['temp']),
            'feels_like': round(data['main']['feels_like']),

            'description': data['weather'][0]['description'].title(),
            'icon': data['weather'][0]['icon'],

            'humidity': data['main']['humidity'],
            'pressure': data['main']['pressure'],

            'visibility': round(
                data.get('visibility', 0) / 1000,
                1
            ),

            'wind_speed': data['wind']['speed'],

            'sunrise': datetime.fromtimestamp(
                data['sys']['sunrise']
            ).strftime('%I:%M %p'),

            'sunset': datetime.fromtimestamp(
                data['sys']['sunset']
            ).strftime('%I:%M %p')
        }

        return weather_info

    except Exception as e:
        print("Error:", e)
        return None


if __name__ == '__main__':
    app.run(debug=True)