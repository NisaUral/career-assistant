import os
import json
import requests
import PySimpleGUI as sg
from dotenv import load_dotenv

load_dotenv()
API_BASE = os.getenv("API_BASE_URL", "http://localhost:8000")
loaded_data = {}

layout = [
    [sg.Text("Web Sonuç Dosyası (.json):"), sg.Input(key="json_path", enable_events=True), sg.FileBrowse(file_types=(("JSON","*.json"),))],
    [sg.Button("Yükle Web Sonucu"), sg.Button("Web Chatbot Öner")],
    [sg.Text("Karakter Tipi:"), sg.Text("", key="mbti_type")],
    [sg.Text("Web'den Gelen Meslek Önerileri:"), sg.Listbox(values=[], size=(50,4), key="web_recs")],
    [sg.HorizontalSeparator()],
    [sg.Text("--- Profil Bazlı Öneri ---")],
    [sg.Text("İlgi Alanları:"), sg.Input(key="interests")],
    [sg.Text("Yetenekler:"), sg.Input(key="skills")],
    [sg.Text("Deneyim (isteğe bağlı):")],
    [sg.Multiline(key="experience", size=(50,4))],
    [sg.Button("Profil Bazlı Öner"), sg.Button("Çıkış")],
    [sg.Output(size=(60,10))]
]

window = sg.Window("Masaüstü Meslek Aracı", layout, finalize=True)

while True:
    event, values = window.read()
    if event in (sg.WIN_CLOSED, "Çıkış"):
        break

    if event == "Yükle Web Sonucu":
        try:
            with open(values["json_path"], 'r', encoding='utf-8') as f:
                loaded_data = json.load(f)
            window["mbti_type"].update(loaded_data.get("type", ""))
            window["web_recs"].update(loaded_data.get("recommendations", []))
        except Exception as e:
            sg.popup_error(f"Dosya okunamadı: {e}")

    if event == "Web Chatbot Öner":
        answers = loaded_data.get("answers")
        if not answers:
            sg.popup_error("Önce Web Sonuç Dosyasını yükleyin.")
        else:
            try:
                resp = requests.post(f"{API_BASE}/evaluate-mbti", json={"answers": answers})
                resp.raise_for_status()
                data = resp.json()
                window["mbti_type"].update(data.get("type", ""))
                window["web_recs"].update(data.get("recommendations", []))
            except Exception as e:
                sg.popup_error(f"API hatası: {e}")

    if event == "Profil Bazlı Öner":
        payload = {"interests": values["interests"], "skills": values["skills"], "experience": values["experience"]}
        try:
            resp = requests.post(f"{API_BASE}/recommend-profile", json=payload)
            resp.raise_for_status()
            data = resp.json()
            print("Profil Bazlı Önerilen Meslekler:")
            for rec in data.get("recommendations", []):
                print(f" - {rec}")
        except Exception as e:
            sg.popup_error(f"API hatası: {e}")

window.close()