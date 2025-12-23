"""
predict.py

Eğitilmiş klasik ML modelini kullanarak
tek bir görüntü için tahmin yapar.

- Model (.pkl)
- LabelEncoder (.pkl)
- Görüntü yolu

çıktı olarak:
- Bitki
- Hastalık
- Türkçe isimler
- Olasılık bilgileri
- Hastalık açıklamaları

döndürür.
"""

import numpy as np
import pickle
from PIL import Image
import disease_info


def preprocess_image(image_path, img_size=(64, 64)):
    """
    Tek bir resmi model için hazırlar.
    """
    img = Image.open(image_path).convert("RGB")
    img = img.resize(img_size)
    arr = np.asarray(img, dtype=np.float32) / 255.0
    return arr.flatten().reshape(1, -1)


def predict_image(model_path, encoder_path, image_path):
    """
    Model ve encoder kullanarak tahmin yapar.
    """
    # Modeli yükle
    with open(model_path, "rb") as f:
        model = pickle.load(f)

    # LabelEncoder yükle
    with open(encoder_path, "rb") as f:
        le = pickle.load(f)

    # Görüntüyü hazırla
    X = preprocess_image(image_path)

    # Sayısal tahmin
    pred_encoded = model.predict(X)[0]

    # ⚠️ KRİTİK SATIR – int → string
    label_str = le.inverse_transform([pred_encoded])[0]

    # Olasılıklar (varsa)
    top_predictions = []
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(X)[0]
        top_idx = np.argsort(probs)[::-1][:3]
        for i in top_idx:
            lbl = le.inverse_transform([i])[0]
            plant_tr, disease_tr = disease_info.translate_parts(lbl)
            top_predictions.append({
                "label": lbl,
                "pretty": f"{plant_tr} → {disease_tr}",
                "proba": float(probs[i])
            })

    # Türkçe isimler
    plant_tr, disease_tr = disease_info.translate_parts(label_str)

    # Hastalık bilgisi
    info = disease_info.get_info(label_str)

    return {
        "label": label_str,
        "plant": label_str.split("||")[0],
        "disease": label_str.split("||")[-1] if "||" in label_str else "",
        "plant_tr": plant_tr,
        "disease_tr": disease_tr,
        "top_predictions": top_predictions,
        "info": info
    }
