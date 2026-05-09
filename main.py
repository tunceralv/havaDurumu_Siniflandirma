from src.model_loader import WeatherClassifier
from src.arayuz import baslat_arayuz


def main():
    model_path = "model/best_weather_cnn.pth"

    model = WeatherClassifier(model_path)

    baslat_arayuz(model)


if __name__ == "__main__":
    main()