# IoT Device-Server Simulation

Bu proje, bir IoT cihazının (akıllı priz/smart plug) veri üretip bir sunucuya göndermesini simüle eden bir Python projesidir.  
Gerçek zamanlı veri akışı ve cihaz durumu yönetimi içerir.

## 🚀 Özellikler

- **Gerçek zamanlı veri gönderimi**: Device terminali her 5 saniyede bir ON/OFF durum ve güç tüketimi gönderir.
- **Backend (Flask server)**: Cihazdan gelen JSON verilerini alır ve loglar.
- **Portföy kanıtı**: Terminal screenshot’ları projeyi doğrular.
- **Modüler yapı**: Device ve server ayrı dosyalar.

## 🗂 Dosya Yapısı

project/
├── server.py # Backend sunucu
├── device.py # IoT cihaz simülasyonu
├── device_basic.py # Offline cihaz simülasyonu
├── README.md # Proje açıklaması
└── screenshots/
├── device-server-communication.png
└── project-structure.png


## 📸 Screenshots

**Gerçek zamanlı cihaz → sunucu iletişimi:**

![Device-Server Communication](screenshots/device-server-communication.png)

**Proje klasör yapısı:**

![Project Structure](screenshots/project-structure.png)

## 🛠 Kullanılan Teknolojiler

- Python 3.12
- Flask (Backend sunucu)
- Requests (HTTP client)
- Terminal tabanlı veri simülasyonu

## ⚡ Çalıştırma

1. Gerekli kütüphaneleri yükle:
```bash
pip install flask requests
Server’ı çalıştır:

python server.py
Yeni terminalde Device’i çalıştır:

python device.py
Server terminalinde veri alındığını, Device terminalinde veri gönderildiğini görebilirsin.

🎯 Öğrenilenler
Client → Server iletişimi

JSON veri formatı

Real-time data akışı simülasyonu

Temel IoT ve backend mantığı