\# 🎬 AI-Powered Movie Recommendation System



Yapay zeka ve Doğal Dil İşleme (NLP) teknikleri kullanılarak geliştirilmiş, içerik tabanlı (Content-Based) bir film öneri sistemidir. Streamlit kullanılarak interaktif bir web arayüzü haline getirilmiş olup, kullanıcıların aradıkları filmlere benzer yapımları saniyeler içinde bulmalarını sağlar.



Bu proje, veri bilimi ve makine öğrenmesi yeteneklerini sergilemek amacıyla hazırlanmıştır.



\---



\## ✨ Özellikler



\- \*\*İçerik Tabanlı Filtreleme:\*\* Filmlerin tür (genre) bilgilerini kullanarak aralarındaki matematiksel benzerliği hesaplar.

\- \*\*NLP \& Vektörleştirme (TF-IDF):\*\* Film türlerindeki metin verilerini `TfidfVectorizer` kullanarak sayısal matrislere dönüştürür.

\- \*\*Kosinüs Benzerliği (Cosine Similarity):\*\* Vektörel uzaydaki filmler arasındaki açıyı hesaplayarak en mantıklı ve en yüksek eşleşme skoruna sahip filmleri önerir.

\- \*\*Dinamik Arama Motoru:\*\* Kullanıcının manuel olarak film ismi girmesine ve büyük/küçük harf bağımsız anında eşleşme bulmasına olanak tanır.

\- \*\*Cache (Önebellek) Optimizasyonu:\*\* Veri setinin ve benzerlik matrislerinin her seferinde yeniden yüklenmesini engelleyerek yüksek performans sağlar.



\---



\## 🛠️ Kullanılan Teknolojiler



\- \*\*Programlama Dili:\*\* Python 3.x

\- \*\*Web Framework:\*\* Streamlit

\- \*\*Veri Manipülasyonu:\*\* Pandas

\- \*\*Makine Öğrenmesi (NLP/Benzerlik):\*\* Scikit-Learn (TF-IDF, Cosine Similarity)

\- \*\*Geliştirme Ortamı:\*\* Jupyter Notebook (Analiz için) / VS Code (App için)



\---



\## 📂 Proje Hiyerarşisi (Vitrin Düzeni)



```text

Movie\_Recommendation\_System/

│

├── app.py                      # Streamlit arayüzü ve ana uygulama kodu

├── proje\_analiz.ipynb          # Veri analizi, temizleme ve model geliştirme denemeleri

├── movies.csv                  # Modelin kullandığı temizlenmiş film ve tür veri seti

├── requirements.txt            # Uygulamanın çalışması için gereken kütüphaneler

├── .gitignore                  # GitHub'a yüklenmeyecek gereksiz dosyalar

└── README.md                   # Proje tanıtım ve kullanım kılavuzu

