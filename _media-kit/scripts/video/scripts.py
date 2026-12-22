# Voiceover scripts (Bahasa Malaysia). Each line: (scene_id, text).
# Scene ids map to scene functions in scenes.py.
CTA = lambda feat: f"Terokai {feat} di jejaksamawi.my. Pautan di bio."

VIDEOS = {
 "01-perkenalan": {
  "title": ("Jejak Samawi", "Salasilah tradisi samawi"),
  "pill": "Perkenalan",
  "lines": [
   ("v1_hook",   "Dari mana asal-usul para nabi, bangsa dan bahasa dunia?"),
   ("v1_what",   "Jejak Samawi ialah peta salasilah interaktif tradisi samawi, dari Adam hingga hari ini."),
   ("v1_card",   "Setiap tokoh mempunyai kad bersumber: tempat, tempoh, perbezaan pandangan dan rujukan."),
   ("v1_src",    "Al-Quran dan hadis menjadi sumber utama, disokong oleh Taurat, Bible dan rekod sejarah."),
   ("v1_legend", "Warna garisan menunjukkan jenis sumber, dan garisan putus-putus menandakan sambungan yang tidak pasti."),
   ("v1_four",   "Laman ini mempunyai empat ciri utama."),
   ("v1_f1",     "Pokok Induk: salasilah tokoh yang boleh dicari, dilipat dan dibuka kadnya."),
   ("v1_f2",     "Peta Induk: glob tiga dimensi yang menunjukkan lokasi tokoh mengikut negara dan zaman."),
   ("v1_f3",     "Sungai Bangsa: jalur masa bangsa-bangsa dunia, disusun mengikut wilayah."),
   ("v1_f4",     "Evolusi Bahasa: keluarga bahasa, dari bahasa induk purba hingga bahasa hari ini."),
   ("v1_refs",   "Semua rujukan pula dikumpul dalam satu senarai yang boleh dicari dan disusun."),
   ("cta",       "Terokai sendiri di jejaksamawi.my. Pautan di bio."),
  ]},
 "02-pokok-induk": {
  "title": ("Pokok Induk", "Salasilah dalam satu pokok"),
  "pill": "Pokok Induk",
  "lines": [
   ("p_intro",  "Ini Pokok Induk, salasilah tradisi samawi dalam satu pokok yang boleh diterokai."),
   ("p_search", "Mula dengan kotak carian. Taip nama tokoh, dan pokok akan membawa anda terus kepadanya."),
   ("p_tap",    "Tekan mana-mana nama untuk membuka kad tokoh itu."),
   ("p_card",   "Kad memaparkan nama Arab, tempoh, ibu bapa, pasangan dan anak. Setiap nama boleh ditekan untuk berpindah."),
   ("p_views",  "Di bawahnya ada tempat, perbezaan pandangan, serta pandangan tiga tradisi dan kajian akademik."),
   ("p_mapref", "Peta lokasi menunjukkan tempat yang berkaitan, dan setiap kad disertakan rujukan."),
   ("p_nav",    "Butang Sebelum dan Seterusnya membawa anda ke tokoh lain, dan Kongsi tokoh menghantar pautannya."),
   ("p_fold",   "Kembali ke pokok. Butang tolak dan tambah pada sesuatu nama melipat atau membuka cabangnya."),
   ("p_zoom",   "Butang zum mendekatkan atau menjauhkan pokok. Muat semua memaparkan seluruh pokok dalam satu skrin."),
   ("p_short",  "Ringkaskan melipat cabang-cabang besar supaya pokok lebih kemas, dan Skrin penuh membesarkan paparan."),
   ("p_legend", "Warna garisan menunjukkan jenis sumber, dan garisan putus-putus bermaksud sambungan yang tidak pasti."),
   ("cta",      CTA("Pokok Induk")),
  ]},
 "03-peta-induk": {
  "title": ("Peta Induk", "Tokoh di atas glob"),
  "pill": "Peta Induk",
  "lines": [
   ("m_intro",  "Ini Peta Induk, glob tiga dimensi yang menunjukkan lokasi tokoh tradisi samawi."),
   ("m_drag",   "Seret untuk memusingkan glob, dan gunakan butang tambah atau tolak untuk zum."),
   ("m_heat",   "Negara berwarna mempunyai tokoh. Lebih terang warnanya, lebih ramai tokohnya."),
   ("m_country","Tekan sebuah negara. Glob akan terbang ke situ dan memaparkan senarai tokohnya."),
   ("m_open",   "Pilih satu nama, kemudian buka kadnya untuk membaca maklumat penuh dalam Pokok Induk."),
   ("m_search", "Mahu terus ke tokoh tertentu? Taip namanya dalam kotak carian."),
   ("m_filter", "Butang Tamadun menapis tokoh mengikut tamadun, dan Panduan warna menerangkan maksud setiap warna."),
   ("m_tl",     "Hidupkan Garis masa, kemudian gerakkan gelangsar tahun untuk melihat tokoh mengikut zaman."),
   ("m_play",   "Pilih julat tahun, tunjuk atau sembunyikan legenda, dan tekan Main untuk melihat zaman bergerak."),
   ("m_jump",   "Dari kad tokoh pula, tekan Lihat di Peta Induk untuk melompat terus ke lokasinya."),
   ("m_fit",    "Butang Muat semua memaparkan seluruh glob, dan Skrin penuh membesarkannya."),
   ("cta",      CTA("Peta Induk")),
  ]},
 "04-sungai-bangsa": {
  "title": ("Sungai Bangsa", "Jalur masa bangsa dunia"),
  "pill": "Sungai Bangsa",
  "lines": [
   ("s_intro",  "Ini Sungai Bangsa, dalam tab Jadual Bangsa: jalur masa bangsa-bangsa dunia dari zaman purba hingga kini."),
   ("s_lane",   "Setiap jalur ialah satu bangsa, dan masa bergerak dari kiri ke kanan."),
   ("s_morph",  "Sesebuah jalur boleh bertukar nama atau bahasa, bercabang, diserap ke dalam bangsa lain, atau berterusan hingga hari ini."),
   ("s_color",  "Warna jalur menunjukkan keluarga bahasa bangsa itu."),
   ("s_region", "Pilih wilayah untuk memfokus pada satu kawasan dunia."),
   ("s_search", "Atau taip dalam kotak carian: nama bangsa, nama lamanya, atau bahasanya."),
   ("s_tap",    "Tekan sebuah jalur untuk membuka kad bangsa."),
   ("s_card",   "Kad itu menunjukkan fasa nama dan bahasa, serta bagaimana bangsa itu bermula dan berakhir."),
   ("s_rel",    "Ia juga menyenaraikan hubungan dengan bangsa lain, kad berkaitan dalam Pokok Induk, dan sumbernya."),
   ("s_page",   "Setiap bangsa juga mempunyai halaman sendiri yang boleh anda kongsi."),
   ("cta",      CTA("Sungai Bangsa")),
  ]},
 "05-evolusi-bahasa": {
  "title": ("Evolusi Bahasa", "Hutan neuron bahasa"),
  "pill": "Evolusi Bahasa",
  "lines": [
   ("e_intro",  "Ini Evolusi Bahasa, hutan neuron bahasa-bahasa dunia."),
   ("e_neuron", "Setiap keluarga bahasa ialah satu neuron, dan badan selnya ialah bahasa induk keluarga itu."),
   ("e_grow",   "Setiap bahasa diletakkan pada kawasannya di peta dunia, dan dahannya tumbuh ke atas mengikut masa."),
   ("e_contact","Garisan berwarna ialah sentuhan antara bahasa: tulisan, pinjaman kata, peralihan bahasa dan terjemahan."),
   ("e_toggle", "Tekan jenis sentuhan pada legenda untuk menyembunyikan atau memaparkannya."),
   ("e_rotate", "Seret untuk memutar model, atau tekan Putar 3D untuk putaran automatik. Set semula mengembalikan paparan asal."),
   ("e_card",   "Tekan satu neuron atau dahan untuk membuka kad bahasanya: tempoh, kawasan, salasilah, sentuhan dan rujukan."),
   ("e_crumb",  "Laluan dahan di bahagian atas menunjukkan kedudukan bahasa itu dalam keluarganya."),
   ("e_family", "Butang Keluarga memilih keluarga yang dipaparkan, atau tekan Ini sahaja untuk melihat satu keluarga."),
   ("e_layers", "Peta dunia dan Lapisan tradisi boleh dihidupkan atau dimatikan, dan pilihan Label mengawal nama yang dipaparkan."),
   ("e_time",   "Gerakkan gelangsar tahun atau tekan Main untuk melihat bahasa tumbuh. Dahan yang pudar ialah bahasa yang telah pupus."),
   ("cta",      CTA("Evolusi Bahasa")),
  ]},
 "06-bukan-kisah-nabi": {
  "title": ("Jejak Samawi", "Bukan kisah nabi sahaja"),
  "pill": "Tentang",
  "title_pill": "Tentang",
  "lines": [
   ("n_hook",   "Jejak Samawi bukan kisah nabi sahaja."),
   ("n_spine",  "Salasilah para nabi ialah tulang belakangnya, berpandukan al-Quran dan hadis sebagai rujukan utama."),
   ("n_branch", "Dari situ, pokok ini bercabang kepada sejarah manusia secara keseluruhan:"),
   ("n_cats",   "keluarga dan sahabat, khalifah dan sultan, raja dan permaisuri, pemerintah tamadun purba, bangsa dan bahasa dunia."),
   ("n_legend", "Tokoh daripada legenda, hikayat dan mitos turut dimasukkan sebagai rujukan,"),
   ("n_origin", "supaya anda dapat melihat bagaimana setiap bangsa menceritakan asal-usulnya."),
   ("n_mark",   "Setiap satu ditanda dengan jelas, supaya mudah dibezakan daripada nas dan rekod sejarah."),
   ("n_count",  "Lebih 5,000 tokoh, setiap satu disertakan rujukan."),
   ("cta",      "Terokai di jejaksamawi.my. Pautan di bio."),
  ]},
 # SAMPLE educational video (scenes in scenes_example.py). Copy this block for a new video.
 "99-contoh": {
  "title": ("Puasa umat terdahulu", "Siri Ramadan"),
  "pill": "Siri Ramadan",
  "title_pill": "Siri Ramadan",
  "art": "art_title_globe",
  "lines": [
   ("ex_hook",  "Adakah puasa amalan baharu?"),
   ("ex_ayah",  "Al-Quran menyebut puasa diwajibkan juga ke atas umat sebelum kita."),
   ("ex_place", "Al-Quran mula diturunkan pada bulan Ramadan, di Gua Hira' berhampiran Makkah."),
   ("ex_era",   "Dari zaman ke zaman, puasa menjadi ibadah dalam tradisi samawi."),
   ("cta",      "Terokai jejak para nabi di jejaksamawi.my. Pautan di bio."),
  ]},
}

WPS = 2.25      # estimated words per second for a calm adult male narrator
GAP = 0.9       # pause after each line
# Story-video template (approved 17 Dec 2026). Copy this block for each Generasi Nabi episode.
VIDEOS["js014-matlamat"] = {
  "title": ("Matlamat Jejak Samawi", "Mengapa ia dibina?"),
  "pill": "Perkenalan",
  "title_pill": "Perkenalan",
  "art": "art_js014",
  "subs": False,        # story-video draft: no subtitles; set True for the final, after the voice-over
  "stage_dy": 90,       # no subtitle box, so the stage sits 90 px lower; set 0 when subs is True
  "lines": [
   ("z_hook", "Mengapa Jejak Samawi dibina?"),
   ("z_single", "Kita biasa mendengar kisah para nabi sebagai kisah yang berdiri sendiri. Satu nama. Satu mukjizat. Satu pengajaran."),
   ("z_place", "Tetapi setiap nabi hidup di sebuah tempat, pada satu zaman, di tengah-tengah kaum yang mempunyai bahasa, budaya dan sejarahnya sendiri."),
   ("z_egypt", "Nabi Yusuf a.s. dibesarkan di Mesir. Nabi Musa a.s. pula berdepan Firaun, penguasa negeri yang sama."),
   ("z_questions", "Siapakah yang hidup sezaman dengan mereka? Bangsa apa? Bahasa apa yang dituturkan? Dan ke mana keturunan mereka bercabang selepas itu?"),
   ("z_lens", "Jejak Samawi mahu melihat sejarah kenabian dalam lensa yang lebih luas: lensa sejarah manusia dan tamadun."),
   ("z_ayah4913", "Al-Quran sendiri menyebut, manusia dijadikan berbangsa-bangsa dan bersuku-suku supaya saling mengenali."),
   ("z_notjust", "Tetapi sejarah bukan sekadar nama, tarikh dan peta. (jeda)"),
   ("z_life", "Sejarah ialah kisah kehidupan."),
   ("z_ayah2520", "Para rasul juga makan, dan berjalan di pasar-pasar."),
   ("z_ayah18110", "Nabi Muhammad ﷺ diperintah untuk menyatakan bahawa baginda hanyalah manusia seperti kita, yang menerima wahyu."),
   ("z_four", "Ada kegembiraan. Ada pengorbanan. Ada cinta. Dan ada kesedihan. (jeda)"),
   ("z_well", "Seorang anak muda dicampak ke dalam perigi oleh saudara-saudaranya sendiri."),
   ("z_father", "Seorang ayah menangisi anak kesayangannya, sehingga matanya menjadi putih kerana kesedihan."),
   ("z_hills", "Seorang ibu berlari di antara dua bukit, mencari air untuk anaknya yang kehausan. (jeda)"),
   ("z_real", "Ini bukan legenda yang jauh. Ini kisah manusia yang pernah hidup, merasa, dan diuji."),
   ("z_ayah12111", "Pada kisah-kisah mereka, kata al-Quran, ada pengajaran bagi orang yang berakal."),
   ("z_goal", "Itulah matlamat Jejak Samawi: menghidupkan semula sejarah para nabi dan manusia terdahulu,"),
   ("z_pillars", "dan menyusunnya dalam satu gambaran yang bersumber: salasilah, peta, bangsa dan bahasa."),
   ("z_stat", "Lebih 5,000 tokoh, setiap satu disertakan rujukan."),
   ("z_series", "Dan kisahnya bermula dengan siri Generasi Nabi: para nabi, dari Adam a.s., diceritakan bersama zaman dan tamadun mereka."),
   ("z_close", "Kerana mereka, sama seperti kita. (jeda)"),
   ("cta", "Terokai di jejaksamawi.my. Pautan di bio."),
  ]}

LEAD_IN = 1.6   # title shown before first line
TAIL = 2.4      # hold on CTA after last line

JEDA = 1.2      # extra silence for each "(jeda)" marker in a line (story videos)

def est_dur(text):
    n_jeda = text.count("(jeda)")
    words = len(text.replace("(jeda)", "").split())
    return round(words / WPS + GAP + JEDA * n_jeda, 2)

if __name__ == "__main__":
    for k, v in VIDEOS.items():
        tot = LEAD_IN + TAIL + sum(est_dur(t) for _, t in v["lines"])
        print(k, round(tot, 1), "s")
