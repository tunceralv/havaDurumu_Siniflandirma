import torch
import torch.nn as nn
from torchvision import transforms
from PIL import Image
from pathlib import Path


class WeatherCNN(nn.Module):
    def __init__(self, num_classes):
        super(WeatherCNN, self).__init__()

        self.features = nn.Sequential(
            # Giriş: 3 x 128 x 128
            nn.Conv2d(in_channels=3, out_channels=32, kernel_size=3, padding=1),
            nn.BatchNorm2d(32),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            # Çıkış: 32 x 64 x 64

            nn.Conv2d(in_channels=32, out_channels=64, kernel_size=3, padding=1),
            nn.BatchNorm2d(64),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            # Çıkış: 64 x 32 x 32

            nn.Conv2d(in_channels=64, out_channels=128, kernel_size=3, padding=1),
            nn.BatchNorm2d(128),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            # Çıkış: 128 x 16 x 16

            nn.Conv2d(in_channels=128, out_channels=256, kernel_size=3, padding=1),
            nn.BatchNorm2d(256),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2)
            # Çıkış: 256 x 8 x 8
        )

        self.classifier = nn.Sequential(
            nn.Flatten(),

            nn.Linear(256 * 8 * 8, 512),
            nn.ReLU(),
            nn.Dropout(0.5),

            nn.Linear(512, 128),
            nn.ReLU(),
            nn.Dropout(0.3),

            nn.Linear(128, num_classes)
        )

    def forward(self, x):
        x = self.features(x)
        x = self.classifier(x)
        return x


class WeatherClassifier:
    def __init__(self, model_path, class_names=None, image_size=128, device=None):
        self.model_path = Path(model_path)
        self.image_size = image_size

        if class_names is None:
            self.class_names = [
                "cloudy",
                "fogsmog",
                "hail",
                "rain",
                "shine",
                "snow",
                "sunrise"
            ]
        else:
            self.class_names = class_names

        self.device = device or torch.device(
            "cuda" if torch.cuda.is_available() else "cpu"
        )

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model dosyası bulunamadı: {self.model_path}\n"
                f"Beklenen konum örnek: model/best_weather_cnn.pth"
            )

        self.transform = transforms.Compose([
            transforms.Resize((self.image_size, self.image_size)),
            transforms.ToTensor(),
            transforms.Normalize(
                mean=[0.485, 0.456, 0.406],
                std=[0.229, 0.224, 0.225]
            )
        ])

        self.model = WeatherCNN(num_classes=len(self.class_names))

        state_dict = torch.load(
            self.model_path,
            map_location=self.device
        )

        self.model.load_state_dict(state_dict)
        self.model.to(self.device)
        self.model.eval()

        print("Model başarıyla yüklendi.")
        print(f"Model yolu: {self.model_path}")
        print(f"Cihaz: {self.device}")
        print(f"Sınıflar: {self.class_names}")

    def predict(self, image_path):
        image_path = Path(image_path)

        if not image_path.exists():
            raise FileNotFoundError(f"Görsel bulunamadı: {image_path}")

        image = Image.open(image_path).convert("RGB")

        image_tensor = self.transform(image)
        image_tensor = image_tensor.unsqueeze(0)
        image_tensor = image_tensor.to(self.device)

        with torch.no_grad():
            outputs = self.model(image_tensor)
            probabilities = torch.softmax(outputs, dim=1)

            confidence, predicted_index = torch.max(probabilities, dim=1)

        predicted_class = self.class_names[predicted_index.item()]
        confidence_percent = confidence.item() * 100

        probability_dict = {}

        for i, class_name in enumerate(self.class_names):
            probability = probabilities[0][i].item() * 100
            probability_dict[class_name] = probability

        return predicted_class, confidence_percent, probability_dict