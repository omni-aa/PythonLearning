import asyncio

class WeatherForcast():
    def __init__(self,isRaining,isSunny):
        self.isRaining = isRaining
        self.isSunny = isSunny


    def weather_report(self):
        if self.isRaining:
            print("its raining nigga")
        if self.isSunny:
            print("its sunny nigga")

if __name__ == "__main__":
    async def main():
        todayWeather = WeatherForcast(isSunny=False,isRaining=True)
        todayWeather.weather_report()

    asyncio.run(main())