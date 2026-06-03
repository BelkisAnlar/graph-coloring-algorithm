import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# Sayfayı geniş modda açıyoruz
st.set_page_config(layout="wide", page_title="Ayrık Matematik Sunumu")


st.markdown("""
<style>
.slayt-baslik {
    font-size: 36px !important;
    font-weight: 800;
    color: #4DA8DA !important; 
    margin-bottom: 20px;
}
.sunum-kutusu {
    background-color: #F8F9FA !important;
    border-radius: 12px;
    padding: 25px;
    margin-bottom: 25px;
    box-shadow: 2px 4px 10px rgba(0,0,0,0.1);
    border-left: 8px solid;
}
.kutu-mavi { border-left-color: #007BFF !important; }
.kutu-yesil { border-left-color: #28A745 !important; }
.kutu-turuncu { border-left-color: #FD7E14 !important; }

.kutu-baslik {
    font-size: 26px !important;
    font-weight: 900;
    margin-bottom: 15px;
    color: #000000 !important; 
}
.kutu-metin {
    font-size: 22px !important; 
    line-height: 1.6;
    color: #222222 !important; 
}
.kutu-madde {
    font-size: 20px !important;
    margin-bottom: 12px;
    line-height: 1.5;
    color: #222222 !important;
}
</style>
""", unsafe_allow_html=True)


st.title("🎓 Ayrık Matematik: Sınav Çizelgeleme Problemi")
st.markdown("---")


tab1, tab2, tab3, tab4 = st.tabs([
    "📖 1. Problem Nedir?",
    "🧠 2. Teorik Altyapı",
    "⚙️ 3. Algoritma",
    "🚀 4. Canlı Simülasyon"
])

with tab1:
    st.markdown("<div class='slayt-baslik'>1. Problemimiz Nedir ve Nereden Geliyor?</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-mavi'>
        <div class='kutu-baslik'>🎯 Sınav Çizelgeleme (Ana Odak)</div>
        <div class='kutu-metin'>
            Üniversite yönetiminin dönem sonu sınav takvimini hazırladığını düşünün. Bazı öğrenciler aynı anda birden fazla dersi almaktadır.<br><br>
            <b>Amacımız:</b> Hiçbir öğrencinin iki sınavının aynı saate denk gelmeyeceği (çakışmayacağı), en az oturumla biten en verimli sınav takvimini oluşturmaktır.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-yesil'>
        <div class='kutu-baslik'>🧬 Ayrık Matematikteki Kaynağı & NP-Zor</div>
        <div class='kutu-metin'>
            Bu problem, Ayrık Matematiğin kalbinde yer alan <b>Graf Teorisi (Graph Theory)</b> ve <b>Graf Boyama (Graph Coloring)</b> problemlerine dayanır.<br><br>
            Matematiksel olarak bir grafı en az sayıda renk kullanarak boyamak <b>NP-Zor (NP-Hard)</b> bir problemdir. Yani ders ve öğrenci sayısı arttıkça, mükemmel çözümü bulmak yıllar sürebilir. Bu yüzden kesin sonuç yerine, saniyeler içinde harika sonuç veren <b>Sezgisel (Heuristic)</b> algoritmalar kullanırız.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-turuncu'>
        <div class='kutu-baslik'>🌍 Gerçek Hayatta Başka Nerelerde Karşımıza Çıkar?</div>
        <div class='kutu-madde'>🗺️ <b>Harita Renklendirme:</b> Komşu ülkelerin farklı renkte olması (4 Renk Teoremi).</div>
        <div class='kutu-madde'>📱 <b>Frekans Ataması:</b> Yakın baz istasyonlarının sinyal çakışmasını önlemek.</div>
        <div class='kutu-madde'>💻 <b>Derleyici Optimizasyonu (Register Allocation):</b> İşlemcilerde (CPU) bellek çakışmalarını engellemek.</div>
        <div class='kutu-madde'>🧩 <b>Sudoku Bulmacası:</b> Klasik bir Sudoku, aslında her satır ve sütunun birbirine bağlı olduğu bir <b>9-Renk graf boyama problemidir!</b></div>
    </div>
    """, unsafe_allow_html=True)

with tab2:
    st.markdown("<div class='slayt-baslik'>2. Teorik Altyapı: Graf Teorisi</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-mavi'>
        <div class='kutu-baslik'>🔗 Temel Kavramlar ve Modele Dönüştürme</div>
        <div class='kutu-madde'>🔵 <b>Düğümler (Vertices):</b> Her bir dersi temsil eder. Ekranda yuvarlak noktalar olarak göreceğiz.</div>
        <div class='kutu-madde'>〰️ <b>Kenarlar (Edges):</b> Ortak öğrencisi olan (yani çakışan) dersleri birbirine bağlar. Aralarında çizgi olan iki ders çakışıyor demektir.</div>
        <div class='kutu-madde'>🎨 <b>Graf Boyama (Graph Coloring):</b> Birbirine komşu olan hiçbir iki düğümün aynı renge boyanmaması kuralıdır. Buradaki renkler, <b>sınav saatlerini (oturumları)</b> temsil eder.</div>
        <div class='kutu-madde'>🔢 <b>Kromatik Sayı (Chromatic Number):</b> Çakışmaları önleyerek bu grafı boyamak için gereken <i>en az</i> renk (sınav oturumu) sayısıdır.</div>
    </div>
    """, unsafe_allow_html=True)

with tab3:
    st.markdown("<div class='slayt-baslik'>3. Çözüm: Welsh-Powell Algoritması</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-yesil'>
        <div class='kutu-baslik'>⚙️ Algoritma Adımları</div>
        <div class='kutu-metin'>Problemi çözmek için graf boyamada çok etkili olan Welsh-Powell algoritmasını kullandık. Arka planda kodumuz şu adımları izliyor:</div><br>
        <div class='kutu-madde'><b>1. Sıralama:</b> Dersler, çakışma sayılarına (derecelerine) göre büyükten küçüğe doğru sıralanır (En tehlikeliden başlanır).</div>
        <div class='kutu-madde'><b>2. İlk Atama:</b> En çok çakışan ilk derse 1. Oturum (Renk 1) atanır.</div>
        <div class='kutu-madde'><b>3. Kontrol:</b> Sıradaki derse geçilir. Komşularının (çakıştığı derslerin) o an hangi renkleri kullandığına bakılır.</div>
        <div class='kutu-madde'><b>4. En Uygun Rengi Bulma:</b> Komşular tarafından <i>kullanılmayan</i> en küçük numaralı renk (ilk boş oturum) bu derse atanır. Tüm dersler bitene kadar döngü devam eder.</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='sunum-kutusu kutu-mavi' style='margin-bottom: 0px; padding-bottom: 10px;'>
        <div class='kutu-baslik'>💻 Pseudo-Kod (Yalancı Kod)</div>
        <div class='kutu-metin' style='font-size: 18px !important;'>Algoritmanın dilden bağımsız matematiksel mantığı:</div>
    </div>
    """, unsafe_allow_html=True)

    st.code("""
ALGORİTMA WelshPowell_Uyarli(Graf):

    // 1. Adım: Düğümleri sırala
    Sıralı_Dersler = Düğümleri derecelerine göre BÜYÜKTEN KÜÇÜĞE diz

    // 2. Adım: İlk atama
    Sonuçlar[Sıralı_Dersler[0]] = Renk 1

    // 3. Adım: Kalan dersleri boya
    HER Ders İÇİN (Sıralı_Dersler içinde 2. dersten itibaren):

        Komşu_Renkleri = Dersin komşularının kullandığı renkleri bul

        // Kullanılmayan en küçük rengi ara
        Atanacak_Renk = 1
        DÖNGÜ (Atanacak_Renk Komşu_Renkleri içindeyse):
            Atanacak_Renk = Atanacak_Renk + 1

        // 4. Adım: Rengi ata
        Sonuçlar[Ders] = Atanacak_Renk

    DÖNDÜR Sonuçlar
    """, language="javascript")

with tab4:
    st.markdown("<div class='slayt-baslik'>4. Canlı Simülasyon (İnteraktif Uygulama)</div>", unsafe_allow_html=True)
    st.write(
        "Aşağıdan öğrencilerin derslerini değiştirdiğinizde, arkaplanda algoritma anında çalışarak yeni grafı çizecek ve sınav saatlerini (renkleri) çakışmayı önleyecek şekilde yeniden hesaplayacaktır.")


    class Graph:
        def __init__(self, dersler):
            self.dersler = dersler
            self.toplam_ders = len(dersler)
            self.adj = {ders: [] for ders in dersler}

        def add_edge(self, u, v):
            if v not in self.adj[u]: self.adj[u].append(v)
            if u not in self.adj[v]: self.adj[v].append(u)

        def greedy_coloring(self):
            self.dersler.sort(key=lambda ders: len(self.adj[ders]), reverse=True)

            sonuclar = {ders: -1 for ders in self.dersler}
            sonuclar[self.dersler[0]] = 1
            uygunluk = {renk: False for renk in range(1, self.toplam_ders + 1)}

            for u in range(1, self.toplam_ders):
                suanki_ders = self.dersler[u]
                for komsu in self.adj[suanki_ders]:
                    if sonuclar[komsu] != -1: uygunluk[sonuclar[komsu]] = True

                renk = 1
                while renk <= self.toplam_ders:
                    if not uygunluk[renk]: break
                    renk += 1

                sonuclar[suanki_ders] = renk

                for komsu in self.adj[suanki_ders]:
                    if sonuclar[komsu] != -1: uygunluk[sonuclar[komsu]] = False

            return sonuclar


    sol_kolon, sag_kolon = st.columns(2)

    with sol_kolon:
        st.subheader("Öğrenci ve Ders Seçimi (Girdi)")
        ders_havuzu = ["Matematik", "Fizik", "Kimya", "Biyoloji", "Tarih", "İngilizce", "Edebiyat"]

        ali_dersleri = st.multiselect("Ali'nin Dersleri", ders_havuzu,
                                      default=["Matematik", "Fizik", "Tarih", "İngilizce"])
        ayse_dersleri = st.multiselect("Ayşe'nin Dersleri", ders_havuzu, default=["Matematik", "Kimya", "Edebiyat"])
        mehmet_dersleri = st.multiselect("Mehmet'in Dersleri", ders_havuzu, default=["Fizik", "Biyoloji", "İngilizce"])
        zeynep_dersleri = st.multiselect("Zeynep'in Dersleri", ders_havuzu, default=["Kimya", "Tarih", "Edebiyat"])
        can_dersleri = st.multiselect("Can'ın Dersleri", ders_havuzu, default=["Matematik", "Biyoloji"])


    sinav_grafi = Graph(ders_havuzu)

    tum_ogrenci_secimleri = [ali_dersleri, ayse_dersleri, mehmet_dersleri, zeynep_dersleri, can_dersleri]

    for secimler in tum_ogrenci_secimleri:
        for i in range(len(secimler)):
            for j in range(i + 1, len(secimler)):
                sinav_grafi.add_edge(secimler[i], secimler[j])

    sinav_programi = sinav_grafi.greedy_coloring()

    with sag_kolon:
        st.subheader("Canlı Çakışma Grafı (Çıktı)")
        G = nx.Graph()

        for ders, oturum in sinav_programi.items():
            G.add_node(ders, color_index=oturum)

        for ders1, komsular in sinav_grafi.adj.items():
            for ders2 in komsular:
                G.add_edge(ders1, ders2)

        fig, ax = plt.subplots(figsize=(6, 4))
        pos = nx.spring_layout(G, seed=42)

        ders_renkleri = [G.nodes[ders]['color_index'] for ders in G.nodes()]
        kullanilan_renk_sayisi = len(set(sinav_programi.values()))
        cmap = plt.get_cmap('rainbow', max(1, kullanilan_renk_sayisi))

        nx.draw_networkx_nodes(G, pos, node_size=600, node_color=ders_renkleri, cmap=cmap, ax=ax, edgecolors='black')
        nx.draw_networkx_labels(G, pos, font_size=8, font_family="sans-serif", font_weight="bold", ax=ax)
        nx.draw_networkx_edges(G, pos, width=1, ax=ax)

        st.pyplot(fig)