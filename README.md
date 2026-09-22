# Career Assistant

Kullanıcıların kariyer planlaması sorularına, kendi topladığım dokümantasyon kaynaklarından yararlanarak cevap veren bir **RAG (Retrieval-Augmented Generation)** tabanlı chatbot. Hem masaüstü hem web arayüzü üzerinden kullanılabiliyor.

## Problem

Genel amaçlı bir chatbot, kariyer planlaması gibi spesifik konularda yüzeysel ya da güncel olmayan cevaplar verebiliyor. Bu proje, belirli, güvenilir dokümantasyon kaynaklarını bir bilgi tabanına dönüştürüp, chatbot'un cevaplarını bu kaynaklara dayandırmasını sağlıyor — yani model sadece "ezberinden" değil, gerçekten indekslenmiş dokümanlardan yanıt üretiyor.

## Yaklaşım

- **Doküman indeksleme (`index_documents.py`):** Toplanan kariyer/dokümantasyon kaynakları işlenip parçalara ayrılıyor, vektör temsillerine (embedding) çevrilip **ChromaDB**'ye kaydediliyor
- **RAG mantığı (`career_core.py`):** Kullanıcı bir soru sorduğunda, önce ChromaDB'den soruyla en alakalı doküman parçaları getiriliyor (retrieval), sonra bu parçalar bağlam olarak **OpenAI GPT (mini model)** API'sine gönderilip bir cevap üretiliyor (generation)
- **Web API (`career_api.py`):** Chatbot'u bir web servisi olarak sunan API katmanı
- **Masaüstü arayüzü (`masaustu.py`):** Aynı asistana masaüstü uygulaması üzerinden erişim sağlıyor
- **Örnek sorular (`QUESTIONS.py`):** Sistemin test edilmesi için kullanılan örnek soru seti

## Teknolojiler

Python, OpenAI API (GPT-mini), ChromaDB (vektör veritabanı), RAG mimarisi

## Kurulum

```bash
pip install -r requirements.txt
```

`.env` dosyasına kendi OpenAI API anahtarını eklemen gerekiyor:
```
OPENAI_API_KEY=senin_api_anahtarin
```

Dokümanları indekslemek için:
```bash
python index_documents.py
```

Web API'yi başlatmak için:
```bash
python career_api.py
```

Masaüstü uygulamasını başlatmak için:
```bash
python masaustu.py
```

## Notlar

`.env` dosyası repoda örnek olarak yer alıyor, gerçek bir API anahtarı içermiyor — kullanmak isteyen kendi anahtarını girmeli.
