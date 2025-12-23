# Plant Hastalık Tanı - Klasik ML (Türkçe)

Bu proje, Kaggle PlantVillage veri seti kullanılarak klasik makine öğrenmesi modelleriyle
bitki ve hastalık tahmini yapan bir uygulama içerir. Arayüz Streamlit ile hazırlanmıştır ve tamamen Türkçedir.

Dosyalar:
- `model_train.py` : Veri yükleme, ön işleme ve modellerin eğitimi.
- `predict.py` : Tek resim üzerinde tahmin yapan yardımcı fonksiyonlar.
- `disease_info.py` : Hastalık açıklamaları sözlüğü (Türkçe).
- `app.py` : Streamlit arayüzü.
- `requirements.txt` : Gerekli paketler.

Kullanım (örnek):

1. Ortam kurulumu:
```bash
python -m pip install -r requirements.txt
```

2. Eğitim (örnek):
```bash
python model_train.py --data_dir "/path/to/PlantVillage/PlantVillage" --output_dir ./models --img_size 64 64
```

3. Uygulamayı çalıştırma:
```bash
streamlit run app.py
```

Notlar:
- `models/` içine `label_encoder.pkl` ve modeller (.pkl) ile raporlar kaydedilir.
- `disease_info.py` içindeki sözlüğü proje ihtiyaçlarına göre genişletin.
