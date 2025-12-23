"""

streamlit run app.py

Streamlit uygulaması - tamamen Türkçe arayüz.

Kullanım:
streamlit run app.py

Sol panel: model seçimi ve o modelin tanıyabildiği sınıflar.
Orta: yüklenen resim.
Sağ: tahmin edilen bitki, hastalık ve hastalık açıklaması.
"""
import streamlit as st
import os
from PIL import Image
import glob
import pickle
from predict import predict_image
import disease_info


st.set_page_config(page_title='Bitki Hastalık Tanı - Türkçe', layout='wide')

st.title('Bitki Hastalık Tanı Sistemi')
st.markdown('Tamamen Türkçe arayüz ile PlantVillage veri setine dayalı klasik ML modelleri')

# Models klasörü varsayılan
MODELS_DIR = os.path.join(os.path.dirname(__file__), 'models')

def available_models(models_dir=MODELS_DIR):
    if not os.path.exists(models_dir):
        return []
    return sorted([os.path.basename(p)[:-4] for p in glob.glob(os.path.join(models_dir, '*.pkl')) if 'label_encoder' not in p])

with st.sidebar:
    st.header('Ayarlar')
    models = available_models()
    if not models:
        st.warning('models klasörü bulunamadı veya içi boş. Önce eğitim yapıp modelleri kaydedin.')
    model_choice = st.selectbox('Model seçin', options=models if models else ['Yok'])
    st.markdown('---')
    st.subheader('Bu modelin tanıdığı sınıflar')
    if os.path.exists(os.path.join(MODELS_DIR, 'label_encoder.pkl')):
        with open(os.path.join(MODELS_DIR, 'label_encoder.pkl'), 'rb') as f:
            le = pickle.load(f)
        classes = le.classes_.tolist()
        # Kullanıcı-dostu, Türkçe isimler üret
        nice = [disease_info.human_readable_label(c) for c in classes]
        for item in nice:
            st.markdown(f"- {item}")
    else:
        st.info('Label encoder bulunamadı.')

col1, col2, col3 = st.columns([1, 0.6, 1])

with col1:
    st.subheader('Resim yükle')
    uploaded = st.file_uploader('Bilgisayarınızdan bir resim seçin', type=['png', 'jpg', 'jpeg'])
    if uploaded:
        image = Image.open(uploaded).convert('RGB')
        st.image(image, caption='Seçilen resim', width=420)

with col3:
    st.subheader('Tahmin')
    if uploaded and model_choice != 'Yok':
        model_path = os.path.join(MODELS_DIR, f"{model_choice}.pkl")
        encoder_path = os.path.join(MODELS_DIR, 'label_encoder.pkl')
        # Geçici kaydet
        tmp_path = os.path.join('/tmp', uploaded.name)
        with open(tmp_path, 'wb') as f:
            f.write(uploaded.getbuffer())

        if st.button('Tahmin Et'):
            with st.spinner('Tahmin yapılıyor...'):
                res = predict_image(model_path, encoder_path, tmp_path)
            st.markdown('**Tahmin Sonuçları**')
            # Türkçe gösterim varsa kullan
            plant_disp = res.get('plant_tr', res.get('plant', '-'))
            disease_disp = res.get('disease_tr', res.get('disease', '-'))
            st.write(f"**Bitki:** {plant_disp}")
            st.write(f"**Hastalık:** {disease_disp}")
            # Güven (olasılık) ve üst 3 tahmin
            top_preds = res.get('top_predictions', [])
            if top_preds:
                top0 = top_preds[0]
                confidence = int(round(top0['proba'] * 100))
                st.write(f"**Model Güveni:** {confidence}%")
                st.progress(confidence)
                st.markdown('**En Olası 3 Tahmin**')
                for tp in top_preds:
                    pct = int(round(tp['proba']*100))
                    st.write(f"- {tp['pretty']} — {pct}%")
            else:
                st.write('Model olasılık bilgisi sunamıyor.')
            info = res.get('info', {})
            st.markdown('---')
            st.markdown('**Hastalık Açıklaması**')
            st.write(f"**Ad:** {info.get('name', '-')}")
            st.write(f"**Neden:** {info.get('neden', '-')}")
            st.write(f"**Belirtiler:** {info.get('belirtiler', '-')}")
            st.write(f"**Önlemler:** {info.get('onlem', '-')}")
    else:
        st.info('Önce bir resim yükleyin ve model seçin.')

# col2 intentionally left minimal (Model ve Raporlar bilgisi kaldırıldı per istek)
with col2:
    st.markdown('')
