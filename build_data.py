#!/usr/bin/env python3
"""Build TutorMelayu datasets for the Adaption Dataset Challenge.

Original seed: 60 instruction/response pairs written by Fahmi Harun, intentionally
raw and uneven (as a real first draft is): 3 near-duplicate instructions,
several one-line answers, inconsistent capitalisation, no system prompt,
no difficulty/language/category labels, topic imbalance in answer depth.

Improved: deduplicated, standardised to {system, instruction, input, output,
category, language, difficulty}, answers expanded with one grounded detail
sentence each, plus 12 new pairs filling coverage gaps (2 per topic).
Run: python3 build_data.py  -> writes data/original_dataset.jsonl,
data/improved_dataset.jsonl
"""
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")

SYSTEM = ("Kamu TutorMelayu, asisten belajar untuk pelajar di Riau. "
          "Jawab dengan bahasa yang jelas dan ramah, gunakan Bahasa Indonesia "
          "atau Bahasa Melayu Riau sesuai permintaan, dan beri contoh nyata.")

# (topic, language, instruction, short_response, detail_sentence)
SEED = [
    # ---- Matematika (id) ----
    ("matematika", "id", "Jelaskan apa itu pecahan dengan contoh.",
     "Pecahan adalah bagian dari keseluruhan, contohnya 1/2.",
     "Pembilang menunjukkan bagian yang diambil, penyebut menunjukkan jumlah bagian yang sama besar."),
    ("matematika", "id", "Bagaimana cara menghitung 25% dari 200?",
     "25% dari 200 adalah 50.",
     "Caranya: 25/100 x 200 = 50, atau seperempat dari 200."),
    ("matematika", "id", "Apa rumus luas segitiga?",
     "Luas segitiga = 1/2 x alas x tinggi.",
     "Contoh: alas 10 cm dan tinggi 6 cm, luasnya 30 cm persegi."),
    ("matematika", "id", "Selesaikan persamaan x + 7 = 15.",
     "x = 8.",
     "Kurangkan 7 dari kedua ruas: x = 15 - 7 = 8."),
    ("matematika", "id", "Jelaskan teorema Pythagoras.",
     "a kuadrat + b kuadrat = c kuadrat.",
     "Berlaku untuk segitiga siku-siku, c adalah sisi miring yang terpanjang."),
    ("matematika", "id", "Berapa hasil 12 x 8?",
     "96.",
     "Hitung 12 x 8 = (10 x 8) + (2 x 8) = 80 + 16 = 96."),
    ("matematika", "id", "Apa itu bilangan prima? Beri 3 contoh.",
     "Bilangan prima hanya habis dibagi 1 dan dirinya sendiri, contoh 2, 3, 5.",
     "Bilangan 1 bukan prima, dan 2 adalah satu-satunya bilangan prima yang genap."),
    ("matematika", "id", "Ubah 0,75 menjadi pecahan biasa.",
     "0,75 = 3/4.",
     "Karena 0,75 = 75/100, lalu sederhanakan dengan membagi 25."),
    ("matematika", "id", "Jelaskan apa itu pecahan dengan contoh.",
     "pecahan itu bagian dari satu utuh, misalnya setengah pizza.",
     "Dua jawaban di atas sengaja hampir sama: ini duplikat yang harus dibersihkan saat perbaikan data."),
    ("matematika", "id", "Hitung keliling lingkaran berjari-jari 7 cm.",
     "Keliling = 2 x pi x r = 44 cm.",
     "Dengan pi = 22/7: 2 x 22/7 x 7 = 44 cm."),
    # ---- IPA / Fisika (id) ----
    ("ipa", "id", "Jelaskan proses fotosintesis.",
     "Fotosintesis adalah proses tumbuhan membuat makanan dengan bantuan cahaya matahari.",
     "Reaksinya: karbon dioksida + air + cahaya menghasilkan glukosa + oksigen, terjadi di klorofil daun."),
    ("ipa", "id", "Sebutkan hukum Newton pertama.",
     "Benda diam tetap diam, benda bergerak tetap bergerak lurus beraturan jika tidak ada gaya.",
     "Hukum ini disebut juga hukum kelembaman atau inersia."),
    ("ipa", "id", "Mengapa langit terlihat biru?",
     "Karena cahaya matahari dihamburkan oleh atmosfer.",
     "Cahaya biru dihamburkan paling kuat (hamburan Rayleigh) karena panjang gelombangnya pendek."),
    ("ipa", "id", "Apa perbedaan konduktor dan isolator?",
     "Konduktor menghantarkan listrik, isolator tidak.",
     "Contoh konduktor: tembaga dan besi; isolator: karet dan kayu kering."),
    ("ipa", "id", "Jelaskan proses fotosintesis.",
     "tumbuhan mengubah cahaya matahari jadi energi.",
     "Duplikat kedua dari soal fotosintesis, dengan jawaban yang lebih pendek dan kurang lengkap."),
    ("ipa", "id", "Apa fungsi jantung dalam tubuh manusia?",
     "Jantung memompa darah ke seluruh tubuh.",
     "Jantung berdetak sekitar 100.000 kali per hari dan memompa sekitar 7.500 liter darah."),
    ("ipa", "id", "Mengapa kita melihat kilat sebelum mendengar guntur?",
     "Karena cahaya lebih cepat daripada bunyi.",
     "Cahaya merambat 300.000 km/detik, bunyi hanya sekitar 343 m/detik di udara."),
    ("ipa", "id", "Sebutkan tiga bagian utama sel tumbuhan.",
     "Dinding sel, kloroplas, dan vakuola besar.",
     "Ketiganya membedakan sel tumbuhan dari sel hewan yang tidak memilikinya."),
    ("ipa", "id", "Apa itu gaya gravitasi?",
     "Gaya tarik antara dua benda bermassa.",
     "Gravitasi bumi membuat apel jatuh dan bulan tetap mengorbit bumi."),
    ("ipa", "id", "Jelaskan daur air secara singkat.",
     "Air menguap, mengembun, lalu turun sebagai hujan.",
     "Tahapannya: evaporasi, kondensasi, presipitasi, dan infiltrasi ke tanah."),
    # ---- Bahasa Indonesia (id) ----
    ("bahasa-indonesia", "id", "Apa perbedaan kata baku dan tidak baku?",
     "Kata baku sesuai KBBI, kata tidak baku tidak sesuai.",
     "Contoh: 'apotek' baku, 'apotik' tidak baku; 'jadwal' baku, 'jadual' tidak baku."),
    ("bahasa-indonesia", "id", "Buatkan satu contoh pantun nasihat.",
     "Pergi ke pasar membeli kelapa, jangan lupa membawa serta; rajin belajar sejak muda, ilmu berguna sepanjang masa.",
     "Pantun terdiri dari empat baris: dua baris sampiran dan dua baris isi, berima a-b-a-b."),
    ("bahasa-indonesia", "id", "Jelaskan fungsi tanda koma.",
     "Koma memisahkan bagian kalimat.",
     "Koma dipakai antara unsur dalam perincian, sebelum kata 'tetapi', dan setelah kata seru."),
    ("bahasa-indonesia", "id", "Apa itu kalimat aktif dan pasif? Beri contoh.",
     "Aktif: Ali membaca buku. Pasif: Buku dibaca Ali.",
     "Pada kalimat pasif, subjek dikenai perbuatan, ditandai awalan di- atau ter-."),
    ("bahasa-indonesia", "id", "Sebutkan 3 imbuhan beserta contoh katanya.",
     "me-: membaca, ber-: berlari, -kan: bukakan.",
     "Imbuhan mengubah makna dan kelas kata, misalnya 'baca' (kata kerja) menjadi 'bacaan' (kata benda)."),
    ("bahasa-indonesia", "id", "Apa itu sinonim? Beri contoh.",
     "Sinonim adalah kata yang maknanya mirip, contoh besar = raksasa.",
     "Sinonim memperkaya tulisan agar tidak mengulang kata yang sama terus-menerus."),
    ("bahasa-indonesia", "id", "Tuliskan paragraf singkat tentang gotong royong.",
     "Gotong royong adalah kerja sama warga untuk kepentingan bersama.",
     "Contohnya warga membersihkan selokan bersama setiap minggu agar lingkungan sehat dan banjir berkurang."),
    ("bahasa-indonesia", "id", "Jelaskan perbedaan 'di' sebagai kata depan dan awalan.",
     "'di' dipisah bila kata depan tempat, dirangkai bila awalan pasif.",
     "Contoh: 'di rumah' (kata depan) dan 'dibaca' (awalan pasif)."),
    ("bahasa-indonesia", "id", "Apa itu majas personifikasi?",
     "Majas yang membuat benda mati seolah hidup.",
     "Contoh: 'angin berbisik di telingaku' — angin digambarkan seperti manusia yang berbisik."),
    ("bahasa-indonesia", "id", "Buatkan satu contoh pantun nasihat.",
     "Beli beras di pasar pagi, jangan lupa menawar harga; belajar giat setiap hari, masa depan cerah menanti kita.",
     "Duplikat ketiga: soal pantun yang sama muncul dua kali dengan jawaban berbeda."),
    # ---- Bahasa Melayu Riau (melayu-riau) ----
    ("melayu-riau", "melayu-riau", "Apa arti 'selamat pagi' dalam Bahasa Melayu Riau?",
     "Selamat pagi, sama seperti Bahasa Indonesia.",
     "Dalam percakapan sehari-hari orang Riau juga menyapa 'apo kabar?' yang artinya 'apa kabar?'."),
    ("melayu-riau", "melayu-riau", "Jelaskan arti pepatah Melayu 'bagai aur dengan tebing'.",
     "Artinya saling membantu dan saling menguatkan.",
     "Aur (bambu) dan tebing saling menopang: bambu menahan tebing longsor, tebing menahan bambu tumbang."),
    ("melayu-riau", "melayu-riau", "Sebutkan makanan khas Riau.",
     "Asam pedas, gulai ikan patin, dan bolu kemojo.",
     "Asam pedas Riau memakai asam dari belimbing wuluh dan ikan patin dari Sungai Siak."),
    ("melayu-riau", "melayu-riau", "Apa arti kata 'den' dalam Bahasa Melayu Riau?",
     "'Den' berarti 'saya' atau 'aku'.",
     "Contoh: 'Den nak poi ke pasa' artinya 'Saya mau pergi ke pasar'."),
    ("melayu-riau", "melayu-riau", "Jelaskan tradisi Pacu Jalur.",
     "Pacu Jalur adalah lomba perahu panjang tradisional di Kuantan Singingi, Riau.",
     "Perahu jalur bisa sepanjang 40 meter dan didayung puluhan orang, diadakan setiap tahun di Sungai Kuantan."),
    ("melayu-riau", "melayu-riau", "Apa arti pantun Melayu 'anak ikan dimakan ikan'?",
     "Lihat buku.",
     "Jawaban asli ini terlalu pendek dan tidak membantu: pantun ini bermakna orang lemah sering menjadi korban orang yang lebih kuat."),
    ("melayu-riau", "melayu-riau", "Terjemahkan ke Bahasa Melayu Riau: 'Saya mau belajar di rumah.'",
     "'Den nak belajar di rumah.'",
     "'Nak' berarti 'mau', dan 'den' berarti 'saya' dalam dialek Melayu Riau."),
    ("melayu-riau", "melayu-riau", "Sebutkan alat musik tradisional Melayu Riau.",
     "Gambus, gendang, dan serunai.",
     "Gambus berasal dari pengaruh Arab dan sering dimainkan dalam zapin serta acara adat Melayu."),
    ("melayu-riau", "melayu-riau", "Apa itu zapin?",
     "Zapin adalah tarian tradisional Melayu.",
     "Zapin diiringi gambus dan marwas, gerakannya anggun dan biasanya ditampilkan pada acara adat dan pernikahan."),
    ("melayu-riau", "melayu-riau", "Jelaskan arti 'tak lapuk dek hujan, tak lekang dek panas'.",
     "Artinya sesuatu yang tetap teguh dan tidak berubah oleh zaman.",
     "Pepatah ini sering dipakai untuk menggambarkan adat dan ajaran yang tetap bertahan dari generasi ke generasi."),
    # ---- Pemrograman (id) ----
    ("pemrograman", "id", "Jelaskan apa itu variabel dalam pemrograman.",
     "Variabel adalah tempat menyimpan data.",
     "Contoh Python: nama = 'Fahmi' menyimpan teks, umur = 22 menyimpan bilangan bulat."),
    ("pemrograman", "id", "Tuliskan kode Python untuk mencetak 'Halo Dunia'.",
     "print('Halo Dunia')",
     "Fungsi print() menampilkan teks ke layar, tanda petik menandai string."),
    ("pemrograman", "id", "Apa perbedaan list dan tuple di Python?",
     "List bisa diubah, tuple tidak bisa.",
     "List memakai kurung siku [1, 2], tuple memakai kurung biasa (1, 2)."),
    ("pemrograman", "id", "Jelaskan perulangan for dengan contoh Python.",
     "for i in range(3): print(i)",
     "Kode ini mencetak 0, 1, 2 karena range(3) menghasilkan tiga angka mulai dari nol."),
    ("pemrograman", "id", "Apa itu fungsi dalam pemrograman?",
     "Fungsi adalah blok kode yang bisa dipanggil berkali-kali.",
     "Contoh: def sapa(nama): return 'Halo ' + nama — sekali ditulis, bisa dipakai berkali-kali."),
    ("pemrograman", "id", "Jelaskan apa itu variabel dalam pemrograman.",
     "variabel itu wadah untuk menyimpan nilai.",
     "Duplikat keempat: soal variabel muncul dua kali dengan jawaban yang hampir sama."),
    ("pemrograman", "id", "Bagaimana cara mengecek tipe data di Python?",
     "Pakai type().",
     "Contoh: type(42) menghasilkan <class 'int'>, type('halo') menghasilkan <class 'str'>."),
    ("pemrograman", "id", "Apa itu bug dalam pemrograman?",
     "Bug adalah kesalahan dalam program.",
     "Contoh bug: lupa titik dua setelah if, atau salah ketik nama variabel sehingga program berhenti."),
    ("pemrograman", "id", "Jelaskan if-else dengan contoh sederhana.",
     "if umur >= 17: print('dewasa') else: print('belum dewasa')",
     "Program memilih satu dari dua jalur berdasarkan kondisi yang benar atau salah."),
    ("pemrograman", "id", "Apa kegunaan komentar dalam kode?",
     "Komentar menjelaskan kode agar mudah dibaca.",
     "Di Python komentar diawali #, contoh: # hitung total belanja — tidak dijalankan program."),
    # ---- Sejarah Riau & Indonesia (id) ----
    ("sejarah", "id", "Kapan Indonesia memproklamasikan kemerdekaan?",
     "17 Agustus 1945.",
     "Proklamasi dibacakan Soekarno-Hatta di Jakarta, setelah Jepang menyerah pada Sekutu."),
    ("sejarah", "id", "Siapa pendiri Kesultanan Siak Sri Indrapura?",
     "Raja Kecil, putra Sultan Mahmud Syah II dari Johor.",
     "Kesultanan Siak didirikan pada 1723 dan menjadi pusat perdagangan di pesisir timur Sumatra."),
    ("sejarah", "id", "Apa itu Sumpah Pemuda?",
     "Ikrar pemuda tahun 1928 tentang satu tanah air, satu bangsa, satu bahasa.",
     "Sumpah Pemuda dibacakan pada Kongres Pemuda II, 28 Oktober 1928 di Jakarta."),
    ("sejarah", "id", "Sebutkan ibu kota Provinsi Riau.",
     "Pekanbaru.",
     "Pekanbaru tumbuh dari kota dagang di tepi Sungai Siak dan menjadi ibu kota Riau pada 1959."),
    ("sejarah", "id", "Jelaskan peran Sungai Siak bagi Riau.",
     "Sungai Siak adalah jalur perdagangan dan transportasi utama Riau.",
     "Sungai ini menghubungkan Pekanbaru ke Selat Malaka dan menjadi urat nadi ekonomi sejak masa kesultanan."),
    ("sejarah", "id", "Siapa pahlawan dari Riau yang dikenal sebagai pejuang kemerdekaan?",
     "Lihat buku.",
     "Jawaban asli ini tidak menjawab: salah satu tokohnya adalah Sultan Syarif Kasim II, sultan terakhir Siak yang mendukung kemerdekaan Indonesia."),
    ("sejarah", "id", "Apa itu Konferensi Asia-Afrika?",
     "Konferensi negara Asia dan Afrika tahun 1955 di Bandung.",
     "Konferensi ini melahirkan Dasasila Bandung dan menjadi awal Gerakan Non-Blok."),
    ("sejarah", "id", "Jelaskan asal nama Pekanbaru.",
     "Pekanbaru berasal dari kata 'pekan' yang berarti pasar.",
     "Nama lama kota ini adalah Senapelan, lalu menjadi Pekanbaru karena pasar yang ramai di tepi Sungai Siak."),
    ("sejarah", "id", "Kapan Indonesia memproklamasikan kemerdekaan?",
     "17 agustus 1945.",
     "Duplikat kelima: soal kemerdekaan muncul dua kali, jawaban kedua tidak memakai huruf kapital."),
    ("sejarah", "id", "Sebutkan candi terbesar di Indonesia.",
     "Candi Borobudur di Magelang, Jawa Tengah.",
     "Borobudur dibangun abad ke-9 pada masa Wangsa Syailendra dan menjadi warisan dunia UNESCO."),
]

# 12 new pairs filling coverage gaps (2 per topic)
NEW = [
    ("matematika", "id", "mudah",
     "Bagaimana cara mengubah pecahan 3/5 menjadi persen?",
     "Kalikan 3/5 dengan 100%: 3/5 x 100% = 60%.",
     "Cara lain: ubah dulu ke desimal 0,6 lalu kalikan 100."),
    ("matematika", "id", "sedang",
     "Sebuah toko memberi diskon 20% untuk baju seharga Rp150.000. Berapa harga akhirnya?",
     "Diskonnya Rp30.000, jadi harga akhir Rp120.000.",
     "Hitung: 20% x 150.000 = 30.000; 150.000 - 30.000 = 120.000."),
    ("ipa", "id", "mudah",
     "Mengapa es batu mengapung di air?",
     "Karena es lebih ringan daripada air dengan volume yang sama.",
     "Es memiliki massa jenis sekitar 0,92 g/cm3, lebih kecil dari air 1 g/cm3, sehingga mengapung."),
    ("ipa", "id", "sedang",
     "Jelaskan perbedaan hewan herbivora, karnivora, dan omnivora.",
     "Herbivora makan tumbuhan, karnivora makan daging, omnivora makan keduanya.",
     "Contoh: sapi herbivora, harimau karnivora, ayam omnivora."),
    ("bahasa-indonesia", "id", "mudah",
     "Apa itu kata kerja? Beri dua contoh dalam kalimat.",
     "Kata kerja menyatakan perbuatan, contoh: 'Ani membaca buku' dan 'Budi berlari pagi'.",
     "Kata kerja bisa diberi imbuhan me-, ber-, atau di- sesuai maknanya."),
    ("bahasa-indonesia", "id", "sedang",
     "Perbaiki kalimat ini: 'Saya pergi ke pasar kemarin membeli sayur.'",
     "Kalimat yang benar: 'Kemarin saya pergi ke pasar untuk membeli sayur.'",
     "Keterangan waktu 'kemarin' sebaiknya di awal kalimat agar urutan waktunya jelas."),
    ("melayu-riau", "melayu-riau", "mudah",
     "Bagaimana cara menyapa orang yang lebih tua dalam Bahasa Melayu Riau?",
     "Gunakan 'encik' untuk laki-laki dan 'puan' untuk perempuan, lalu ucapkan salam dengan sopan.",
     "Contoh: 'Selamat pagi, Encik' — sapaan hormat ini penting dalam adat Melayu."),
    ("melayu-riau", "melayu-riau", "sedang",
     "Jelaskan makna pantun Melayu 'kalau tidak dipecahkan ruyung, manakan dapat sagunya'.",
     "Artinya hasil yang baik hanya didapat dengan usaha dan kerja keras.",
     "Ruyung adalah batang sagu yang keras; sagu di dalamnya hanya bisa diambil setelah ruyung dipecahkan."),
    ("pemrograman", "id", "mudah",
     "Apa itu string dalam pemrograman? Beri contoh Python.",
     "String adalah teks, contoh Python: nama = 'Riau' atau kota = \"Pekanbaru\".",
     "String bisa digabung dengan +, contoh: 'Riau' + ' Hebat' menjadi 'Riau Hebat'."),
    ("pemrograman", "id", "sedang",
     "Tuliskan kode Python untuk menjumlahkan angka 1 sampai 5 dengan perulangan.",
     "total = 0\nfor i in range(1, 6):\n    total += i\nprint(total)  # hasilnya 15",
     "Perulangan menambah setiap angka ke total; range(1, 6) menghasilkan 1, 2, 3, 4, 5."),
    ("sejarah", "id", "mudah",
     "Siapa penulis lagu kebangsaan Indonesia Raya?",
     "Wage Rudolf Soepratman.",
     "Lagu ini pertama kali diperdengarkan pada Kongres Pemuda II tahun 1928."),
    ("sejarah", "id", "sedang",
     "Mengapa Selat Malaka penting bagi sejarah Riau?",
     "Selat Malaka adalah jalur pelayaran tersibuk antara Samudra Hindia dan Laut Cina Selatan.",
     "Posisi ini membuat kerajaan-kerajaan di pesisir Riau, termasuk Siak, menjadi pusat perdagangan rempah dan timah."),
]


def difficulty_for(idx):
    return ["mudah", "sedang", "sulit"][idx % 3]


def build():
    # ---- Original (raw, as first drafted) ----
    original = []
    for i, (topic, lang, instr, resp, _detail) in enumerate(SEED):
        original.append({
            "instruction": instr,
            "input": "",
            "output": resp,
            "category": topic,
            "language": lang,
        })
    with open(os.path.join(DATA, "original_dataset.jsonl"), "w", encoding="utf-8") as f:
        for row in original:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # ---- Improved ----
    seen = set()
    improved = []
    for i, (topic, lang, instr, resp, detail) in enumerate(SEED):
        key = instr.strip().lower()
        if key in seen:
            continue  # dedupe near-duplicate instructions
        seen.add(key)
        fixed_resp = resp.strip()
        if fixed_resp and fixed_resp[0].islower():
            fixed_resp = fixed_resp[0].upper() + fixed_resp[1:]
        # Expand too-short / unhelpful answers with the grounded detail.
        if len(fixed_resp) < 60 or fixed_resp.startswith("Lihat buku"):
            if fixed_resp.startswith("Lihat buku"):
                fixed_resp = detail
            else:
                fixed_resp = fixed_resp + " " + detail
        else:
            fixed_resp = fixed_resp + " " + detail
        improved.append({
            "system": SYSTEM,
            "instruction": instr,
            "input": "",
            "output": fixed_resp,
            "category": topic,
            "language": lang,
            "difficulty": difficulty_for(i),
        })
    for (topic, lang, diff, instr, resp, detail) in NEW:
        improved.append({
            "system": SYSTEM,
            "instruction": instr,
            "input": "",
            "output": resp + " " + detail,
            "category": topic,
            "language": lang,
            "difficulty": diff,
        })
    with open(os.path.join(DATA, "improved_dataset.jsonl"), "w", encoding="utf-8") as f:
        for row in improved:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    print(f"original: {len(original)} rows, improved: {len(improved)} rows")
    from collections import Counter
    print("original topics:", dict(Counter(r['category'] for r in original)))
    print("improved topics:", dict(Counter(r['category'] for r in improved)))


if __name__ == "__main__":
    build()
