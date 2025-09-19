import os
import json
import streamlit as st
import requests
from QUESTIONS import QUESTIONS

# Streamlit sayfa ayarları
st.set_page_config(page_title="MBTI & Meslek Anketi", layout="centered")
st.title("MBTI & Meslek Anketi")

API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")

# Başlangıç: step ve cevaplar
if "step" not in st.session_state:
    st.session_state.step = 0
    st.session_state.answers = [""] * len(QUESTIONS)

step = st.session_state.step
answers = st.session_state.answers

# Eğer test tamamlanmadıysa soruları göster
if step < len(QUESTIONS):
    question = QUESTIONS[step]
    st.markdown(f"## {question['q']}")
    choice = st.radio(
        "Seçiminiz",
        question["opts"],
        index=0 if answers[step] == "" else question["opts"].index(answers[step]),
        key=f"radio_{step}"
    )
    answers[step] = choice

    # Navigasyon Butonları
    cols = st.columns([1,1,1])
    with cols[0]:
        if st.button("◀ Geri", disabled=(step == 0)):
            st.session_state.step -= 1
            st.rerun()
    with cols[2]:
        last = (step == len(QUESTIONS) - 1)
        label = "Gönder" if last else "İleri ▶"
        if st.button(label, disabled=(answers[step] == "")):
            st.session_state.step += 1
            st.rerun()

# Test tamamlandığında sonuç ekranını göster
elif step == len(QUESTIONS):
    st.write("---")
    st.info("Öneriler hazırlanıyor…")
    try:
        resp = requests.post(
            f"{API_BASE}/evaluate-mbti",
            json={"answers": answers}
        )
        resp.raise_for_status()
        data = resp.json()

        st.success(f"Karakter Tipi: {data['type']}")
        st.subheader("Önerilen Meslekler:")
        for rec in data["recommendations"]:
            st.markdown(f"- {rec}")

        # JSON İndir
        download_data = {
            "type": data["type"],
            "recommendations": data["recommendations"],
            "answers": answers
        }
        st.download_button(
            "Masaüstü Uygulaması için Sonuçları İndir",
            data=json.dumps(download_data, ensure_ascii=False, indent=2),
            file_name="mbti_result.json",
            mime="application/json"
        )
    except Exception as e:
        st.error(f"API hatası: {e}")