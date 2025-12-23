"""
source venv/bin/activate


python model_train.py --data_dir ../PlantVillage --max_per_class 100


model_train.py

Kaggle PlantVillage veri seti kullanılarak
klasik makine öğrenmesi SINIFLANDIRMA modellerinin eğitimi.

- Görüntüler yeniden boyutlandırılır (default 64x64)
- Normalize edilir (0-1)
- Train-Test Split (%80 / %20, stratified)
- StandardScaler uygulanır (data leakage önlenerek)
- LabelEncoder kullanılır
- Modeller eğitilir, değerlendirilir ve kaydedilir
- Eğitim sonuçları CSV ve TXT rapor olarak üretilir

Akademik uyumluluk: YÜKSEK
"""

import os
import argparse
import pickle
import numpy as np
import pandas as pd
from PIL import Image

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.pipeline import Pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_recall_fscore_support,
    classification_report
)

# --------------------------------------------------
# Yardımcı Fonksiyonlar
# --------------------------------------------------

def parse_folder_name(folder_name: str):
    """
    Klasör adını bitki ve hastalık olarak ayırır.
    Örnek:
        Apple___Black_rot -> (Apple, Black rot)
    """
    import re
    tmp = re.sub(r'_{2,}', '||', folder_name)
    if '||' in tmp:
        plant, disease = tmp.split('||', 1)
    elif '_' in tmp:
        plant, disease = tmp.split('_', 1)
    else:
        plant, disease = tmp, 'Unknown'

    return plant.replace('_', ' ').strip(), disease.replace('_', ' ').strip()


def load_dataset(data_dir, img_size=(64, 64), max_per_class=None):
    """
    Veri setini yükler ve ön işler.

    Returns:
        X : numpy array (n_samples, n_features)
        y : numpy array (string label)
    """
    X, y = [], []

    classes = sorted([
        d for d in os.listdir(data_dir)
        if os.path.isdir(os.path.join(data_dir, d))
    ])

    for cls in classes:
        cls_dir = os.path.join(data_dir, cls)
        plant, disease = parse_folder_name(cls)

        files = [
            f for f in os.listdir(cls_dir)
            if f.lower().endswith(('.jpg', '.jpeg', '.png'))
        ]

        if max_per_class:
            files = files[:max_per_class]

        for file in files:
            path = os.path.join(cls_dir, file)
            try:
                img = Image.open(path).convert("RGB")
                img = img.resize(img_size)
                arr = np.asarray(img, dtype=np.float32) / 255.0
                X.append(arr.flatten())
                y.append(f"{plant}||{disease}")
            except Exception as e:
                print(f"Hata (atlanıyor): {path} -> {e}")

    return np.array(X), np.array(y)


# --------------------------------------------------
# Model Eğitimi ve Değerlendirme
# --------------------------------------------------

def train_and_evaluate(X_train, X_test, y_train, y_test, output_dir):
    """
    Modelleri eğitir, değerlendirir ve kaydeder.
    """

    models = {
        "LogisticRegression": LogisticRegression(
            max_iter=1000,
            n_jobs=-1
        ),
        "SVM": SVC(
            kernel="rbf",
            C=1.0,
            probability=True
        ),
        "KNN": KNeighborsClassifier(
            n_neighbors=5,
            metric="euclidean"
        ),
        "DecisionTree": DecisionTreeClassifier(
            max_depth=None,
            random_state=42
        ),
        "RandomForest": RandomForestClassifier(
            n_estimators=100,
            random_state=42,
            n_jobs=-1
        )
    }

    results = []
    os.makedirs(output_dir, exist_ok=True)

    for name, model in models.items():
        print(f"\nEğitiliyor: {name}")

        # Pipeline → Scaling + Model
        pipeline = Pipeline([
            ("scaler", StandardScaler()),
            ("model", model)
        ])

        pipeline.fit(X_train, y_train)
        y_pred = pipeline.predict(X_test)

        acc = accuracy_score(y_test, y_pred)
        precision, recall, f1, _ = precision_recall_fscore_support(
            y_test, y_pred, average="weighted", zero_division=0
        )

        # Modeli kaydet
        model_path = os.path.join(output_dir, f"{name}.pkl")
        with open(model_path, "wb") as f:
            pickle.dump(pipeline, f)

        # Metin raporu
        report = classification_report(y_test, y_pred, zero_division=0)
        with open(os.path.join(output_dir, f"{name}_report.txt"), "w", encoding="utf-8") as f:
            f.write(f"Model: {name}\n\n")
            f.write(report) # type: ignore

        results.append({
            "model": name,
            "accuracy": acc,
            "precision": precision,
            "recall": recall,
            "f1_score": f1,
            "model_path": model_path
        })

        print(f"{name} -> Accuracy: {acc:.4f}")

    return results


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="PlantVillage klasik ML model eğitimi (Türkçe)"
    )
    parser.add_argument("--data_dir", required=True, help="PlantVillage veri klasörü")
    parser.add_argument("--output_dir", default="models", help="Model kayıt dizini")
    parser.add_argument("--img_size", type=int, nargs=2, default=(64, 64))
    parser.add_argument("--max_per_class", type=int, default=None)

    args = parser.parse_args()

    print("Veri yükleniyor...")
    X, y = load_dataset(
        args.data_dir,
        img_size=tuple(args.img_size),
        max_per_class=args.max_per_class
    )

    print(f"Toplam örnek sayısı: {len(y)}")

    # Label Encoding
    le = LabelEncoder()
    y_encoded = le.fit_transform(y)

    # Train-Test Split (Stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y_encoded,
        test_size=0.2,
        random_state=42,
        stratify=y_encoded
    )

    os.makedirs(args.output_dir, exist_ok=True)

    # LabelEncoder kaydet
    with open(os.path.join(args.output_dir, "label_encoder.pkl"), "wb") as f:
        pickle.dump(le, f)

    # Model eğitimi
    results = train_and_evaluate(
        X_train, X_test, y_train, y_test, args.output_dir
    )

    # Özet CSV
    df = pd.DataFrame(results)
    df.to_csv(
        os.path.join(args.output_dir, "training_summary.csv"),
        index=False
    )

    print("\nEğitim tamamlandı. Özet:")
    print(df)


if __name__ == "__main__":
    main()
