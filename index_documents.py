# index_documents.py

import os
from dotenv import load_dotenv
from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings
from langchain.vectorstores import Chroma

load_dotenv()

# 1) İndekslemek istediğin dosyaların tam yolları
file_paths = [
    "docs/karakterler.txt",
    "docs/kariyerleri.txt"
]

# 2) Hepsini TextLoader ile oku
docs = []
for path in file_paths:
    print(f"📄 Yükleniyor: {path}")
    loader = TextLoader(path, encoding="utf-8")
    docs.extend(loader.load())

print(f"✅ Toplam {len(docs)} paragraf/parça okundu.")

# 3) Chunk’lama
splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
    separators=["\n\n", "\n", " ", ""]
)
chunks = splitter.split_documents(docs)
print(f"🔪 Chunk’lama sonucu {len(chunks)} parça oluştu.")

# 4) Embedding & VectorStore
embeddings = OpenAIEmbeddings()
vectordb = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="chroma_db",
    collection_name="kariyerler"
)
vectordb.persist()
print(f"💾 {len(chunks)} parça chroma_db klasörüne kaydedildi.")
