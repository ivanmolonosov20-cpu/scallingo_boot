import telebot
import requests

TelegramBot = "8634786138:AAFaEzau92SE7014KC1TrOp_njUTRsU2WAQ"
WeatherAPI = "33bb4a68a69f496fba6164334260403"

bot = telebot.TeleBot(TelegramBot)

def get_weather(city):
    try:
        url = f"http://api.weatherapi.com/v1/current.json?key={WeatherAPI}&q={city}&api=no&lang=ru"
        otvet = requests.get(url)
        data = otvet.json()

        if "error" not in data:
            location = data["location"]["name"]
            country = data["location"]["country"]
            current = data["current"]
            weather_desc = current["condition"]["text"]
            temp = current["temp_c"]
            humidity = current["humidity"]
            wind_speed = current["wind_kph"]
            weather_report =(
                f"🌍Погода в городе {location}, {country}:\n"
                f"🌤Погода: {weather_desc}\n"
                f"🌡Температура: {temp} градусов \n"
                f"💧Влажность: {humidity} %\n"
                f"💨Скорость ветра: {wind_speed} km/h\n"
            )
        else:
            weather_report = f"Error: {data['error']['message']}"
    except requests.exceptions.RequestException as e:
        weather_report = "Error:Can not report weather"
    return weather_report


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message,"❤️Здравствуйте❤️\n🌤Я бот для погоды🌤\n🌍Напиши мне город , а я напишу вам текущую погоду🌍")

@bot.message_handler(func=lambda message: True)
def send_weather(message):
    city = message.text.strip()
    weather_report = get_weather(city)
    bot.reply_to(message,weather_report)

bot.infinity_polling()


