# Translator Indonesia → Jawa Krama (Console Version) (Kalimat Sehari-Hari)
# PER-KATA 
kamus = {
     "panas":"panas",
     "dingin":"adem",
     "besar":"ageng",
     "kecil":"alit",
     "cepat":"rados",
     "lambat":"aloh",
     "dekat":"cedhak",
     "jauh":"adoh",
     "lama":"dangu",
     "baru":"enggal",
     "membawa":"mbeta",
     "mengantar":"ngladosi",
     "menemukan":"manggih",
     "menaruh":"nempataken",
     "mengingat":"emut",
     "lupa":"kesupen",
     "berjalan":"mlampah",
     "berlari":"mlayu",
     "berhenti":"mandheg",
     "membaca":"maca",
     "menulis":"nyerat",
     "belajar":"sinau",
     "mengajar":"mulang",
     "bermain":"dolanan",
     "menangis":"nangis",
     "tertawa":"guyu",
     "marah":"drembyang",
     "senang":"bungah",
     "sedih":"susuh",
     "takut":"ajrih",
     "malu":"lingsem",
     "membersihkan":"resikaken",
     "mencuci":"ngumbah",
     "memasak":"masak",
     "memotong":"motong",
     "mengikat":"ngiket",
     "membuka":"mbikak",
     "menutup":"nutup",
     "mengisi":"ngisi",
     "mengosongkan":"ngosongaken",
     "menolak":"mboten kersa",
     "menerima":"nampi",
     "mendorong":"ndesek",
     "menarik":"narik",
     "memulai":"miwiti",
     "mengakhiri":"ngendheg",
     "mengobrol":"rembugan",
     "menunggu":"ngentosi",
     "makan":"nedha",
     "minum":"ngunjuk",
     "tidur":"tilem",
     "bangun":"tangi",
     "mandi":"adus",
     "buang air kecil":"pipis",
     "buang air besar":"wêcê",
     "berpakaian":"ngagem rasukan",
     "melepas pakaian":"mbusak rasukan",
     "menggosok gigi":"sikat untu",
     "cuci muka":"umbah rai",
     "keramas":"keramas",
     "beristirahat":"ngaso",
     "duduk":"lenggah",
     "berdiri":"jumeneng",
     "masuk":"mlebet",
     "keluar":"metu",
     "pulang":"mulih",
     "datang":"rawuh",
     "pergi":"tindak",
     "melihat":"mirsa",
     "mendengar":"midanget",
     "berbicara":"ngendika",
     "bertanya":"takon",
     "menjawab":"wales",
     "meminta":"nyuwun",
     "memberi":"paring",
     "menggunakan":"ngginakaken",
     "mengambil":"njupuk",
     "membeli":"tumbas",
     "menjual":"adol",
     "menyimpan":"nyimpen",
     "meminjam":"nyilih",
     "mengembalikan":"mulihaken",


}

def translate_kalimat(teks):
    hasil = []
    
    for kata in teks.split():
        kata_lower = kata.lower()

        if kata_lower in kamus:
            terjemahan = kamus[kata_lower]

            # Pertahankan kapitalisasi kata asli
            if kata.istitle():
                terjemahan = terjemahan.capitalize()
            elif kata.isupper():
                terjemahan = terjemahan.upper()

            hasil.append(terjemahan)
        else:
            hasil.append(kata)  

    return " ".join(hasil)


print("=== Translator Indonesia → Jawa Krama ===")
kalimat = input("Masukkan kalimat: ")

hasil = translate_kalimat(kalimat)
print("Hasil:", hasil)