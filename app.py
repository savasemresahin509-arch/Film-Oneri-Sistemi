import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sayfa Yapılandırması (Şık bir görünüm için)
st.set_page_config(page_title="Film Öneri Sistemi", page_icon="🎬", layout="centered")

st.title("🎬 Yapay Zeka Destekli Film Öneri Sistemi")
st.write("İçerik tabanlı öneri motoru (Cosine Similarity) kullanılarak geliştirilmiştir.")
st.markdown("---")

# Veriyi Önbelleğe Alarak Yüklüyoruz (Hızlı çalışması için)
@st.cache_data
def veri_yukle():
    movies = pd.read_csv('movies.csv')
    movies['clean_genres'] = movies['genres'].str.replace('|', ' ', regex=False)
    
    # NLP & Vektörleştirme
    tfidf = TfidfVectorizer(stop_words='english')
    tfidf_matrix = tfidf.fit_transform(movies['clean_genres'])
    
    # Benzerlik Matrisi
    cosine_sim = cosine_similarity(tfidf_matrix, tfidf_matrix)
    return movies, cosine_sim

try:
    movies, cosine_sim = veri_yukle()

    # --- KULLANICI ARAYÜZÜ ELEMANLARI (GÜNCEL: MANUEL ARAMA DESTEKLİ) ---
    st.subheader("🍿 Beğendiğiniz Bir Filmi Yazın veya Seçin")
    
    # Kullanıcının manuel olarak film adı yazabileceği alan
    aranan_film = st.text_input("Film adını buraya yazın (Örn: Toy Story, Jumanji, Dark Knight):", "")

    # Eğer kullanıcı arama çubuğuna bir şey yazdıysa
    if aranan_film:
        # Kullanıcının yazdığı kelimeyi içeren filmleri filtreliyoruz (büyük/küçük harf duyarsız)
        uyusan_filmler = movies[movies['title'].str.contains(aranan_film, case=False, na=False)]['title'].values
        
        if len(uyusan_filmler) > 0:
            secilen_film = st.selectbox("Eşleşen filmler bulundu, lütfen doğrulamak için seçin:", uyusan_filmler)
        else:
            st.warning("Yazdığınız isimle eşleşen bir film bulunamadı. Lütfen kontrol edin!")
            secilen_film = None
    else:
        # Arama çubuğu boşsa varsayılan olarak ilk 100 filmi listeliyoruz
        secilen_film = st.selectbox("Veya listeden direkt seçin:", movies['title'].values[:100])

    st.markdown("<br>", unsafe_allow_html=True)

    # --- ÖNERİ BUTONU VE ALGORİTMASI ---
    if st.button("Bana Film Öner 🚀"):
        if secilen_film is None:
            st.error("Lütfen önce geçerli bir film adı yazın veya seçin!")
        else:
            # Seçilen filmin indeksini bulma
            idx = movies[movies['title'] == secilen_film].index[0]
            
            # Benzerlik skorlarını sıralama
            sim_scores = list(enumerate(cosine_sim[idx]))
            sim_scores = sorted(sim_scores, key=lambda x: x[1], reverse=True)[1:6] # En benzer 5 film
            
            # Sonuçları ekrana basma
            st.success(f"'{secilen_film}' filmini beğendiyseniz, bunları da sevebilirsiniz:")
            
            for i, score in enumerate(sim_scores, 1):
                film_adi = movies['title'].iloc[score[0]]
                turler = movies['genres'].iloc[score[0]].replace('|', ', ')
                st.markdown(f"**{i}. {film_adi}** \n*Tür: {turler}*")
                st.caption(f"Benzerlik Skoru: %{round(score[1]*100, 2)}")
                st.write("")

except Exception as e:
    st.error(f"Sistem yüklenirken bir hata oluştu: {e}")

# Hoca kriteri için açıklama satırı
st.markdown("---")
st.caption("Bu proje Bilgisayar Programcılığı Bölümü Proje Seçim Formu kriterlerine uygun olarak Streamlit mimarisi ile yerel ortamda (localhost) çalışacak şekilde tasarlanmıştır.")