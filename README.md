# Hava Durumu Görüntü Sınıflandırma Projesi

Bu proje, hava durumu görüntülerini sınıflandırmak amacıyla PyTorch kullanılarak geliştirilmiş bir derin öğrenme uygulamasıdır. Projede görüntüler; `cloudy`, `fogsmog`, `hail`, `rain`, `shine`, `snow` ve `sunrise` sınıflarına ayrılmaktadır.

Model, hazır bir mimari kullanılmadan özel olarak oluşturulmuş bir CNN yapısı ile eğitilmiştir. Eğitilen model daha sonra Tkinter tabanlı masaüstü arayüzüne entegre edilerek kullanıcıların görsel yükleyip tahmin sonucu alması sağlanmıştır.

---

## Projenin Amacı

Bu projenin temel amacı, bir hava durumu görselini analiz ederek ilgili hava durumu sınıfını otomatik olarak tahmin eden bir görüntü sınıflandırma sistemi geliştirmektir.

Proje kapsamında:

- Görüntü veri seti train/validation yapısına uygun şekilde hazırlanmıştır.
- PyTorch ile özel bir CNN modeli geliştirilmiştir.
- Model eğitilmiş ve en iyi doğrulama başarımına sahip ağırlıklar kaydedilmiştir.
- Eğitim sürecine ait loss, accuracy ve confusion matrix gibi analiz grafikleri oluşturulmuştur.
- Eğitilen model Tkinter arayüzü üzerinden test edilebilir hale getirilmiştir.

---

## Kullanılan Teknolojiler

- Python
- PyTorch
- Torchvision
- Tkinter
- Pillow
- Matplotlib
- Seaborn
- Scikit-learn
- NumPy

---

## Sınıflar

Model aşağıdaki hava durumu sınıflarını tahmin etmektedir:

```text
cloudy
fogsmog
hail
rain
shine
snow
sunrise
