"""Daftar 100 wallpaper: id, nama, koleksi, sumber, kilau (kekuatan pendar cahaya)."""
K = {'abstrak': 'Abstrak 3D', 'alam': 'Alam', 'nusantara': 'Nusantara', 'malam': 'Gelap dan hemat baterai', 'angkasa': 'Angkasa', 'lucu': 'Lucu dan hangat', 'islami': 'Islami', 'warna': 'Warna halus', 'kota': 'Kota dan cahaya', 'motif': 'Motif dan pola'}
T = '''
subuh|Subuh di Sungai|nusantara|subuh|0
rumah|Rumah di Atas Sungai|nusantara|a5.rumah|.5
teras|Sawah Bertingkat|nusantara|a3.teras|0
teh|Kebun Teh Pagi|nusantara|a3.teh|0
stupa|Fajar di Puncak Candi|nusantara|a3.stupa|.35
gerbang|Gerbang Fajar|nusantara|a10.gerbang|.3
pinisi|Berlayar ke Senja|nusantara|a10.pinisi|.4
padi|Padi Menguning|nusantara|a9.padi|.35
warung|Warung Malam|nusantara|a8.warung|.5
layang|Musim Layangan|nusantara|a9.layang|0
enggang|Enggang Pulang|nusantara|enggang|0
kawung|Kawung Emas|motif|a6.kawung|.2
mendung|Awan Megamendung|motif|a3.mendung|0
purun|Anyaman Purun|motif|a6.purun|0
sasir_ombak|Sasirangan Ombak|motif|sasir_ombak|0
sasir_haruan|Sasirangan Gigi Haruan|motif|sasir_haruan|0
sasir_kambang|Sasirangan Kambang|motif|sasir_kambang|0
parang|Parang Senja|motif|parang|0
tegel|Tegel Lawas|motif|tegel|0
bauhaus|Balok Warna|motif|bauhaus|0
garis70|Lengkung Tujuh Puluhan|motif|garis70|0
kipas|Kipas Kertas|motif|a2.kipas|0
sutra|Sutra Jingga|abstrak|a1.sutra|0
satin|Satin Zamrud|abstrak|a2.satin|.2
kelereng|Kelereng|abstrak|a1.kelereng|.3
batu|Batu Segi Enam|abstrak|a1.batu|0
kolam_bola|Kolam Bola|abstrak|a2.kolam_bola|0
rantai|Rantai Permen|abstrak|a2.rantai|0
raksa|Logam Cair|abstrak|a2.raksa|.35
menara|Menara Pilin|abstrak|a2.menara|0
ngarai_kertas|Ngarai Kertas|abstrak|a2.ngarai_kertas|0
simpul|Simpul Pelangi|abstrak|a2.simpul|0
landak|Landak Laut|abstrak|a2.landak|0
kubus|Gelombang Kubus|abstrak|a7.kubus|.2
akrilik|Akrilik|abstrak|a8.akrilik|0
topografi|Peta Kertas|abstrak|a7.topografi|0
embun|Embun Pelangi|abstrak|a7.embun|.2
gelembung|Gelembung Sabun|abstrak|a8.gelembung|.3
intan|Intan Martapura|abstrak|a7.intan|.5
balon|Balon Udara|alam|a3.balon|.2
gumuk|Gumuk Pasir|alam|a3.gumuk|.3
laut|Laut Senja|alam|a3.laut|.5
pulau|Pulau Kecil|alam|a8.pulau|0
gunung|Gunung dan Danau|alam|a7.gunung|.3
pinus|Hutan Pinus Berkabut|alam|a7.pinus|.3
lembah_kertas|Lembah Rusa|alam|a9.lembah_kertas|0
teratai|Teratai Malam|alam|a4.teratai|.5
monstera|Daun Monstera|alam|a4.monstera|0
kamboja|Kamboja Mengapung|alam|a9.kamboja|0
koi|Kolam Koi|alam|a7.koi|0
kunang|Kunang-Kunang|alam|a9.kunang|.8
pantai|Pantai Nyiur|alam|pantai|0
mercusuar|Mercusuar|alam|a5.mercusuar|.6
emas_hitam|Garis Emas|malam|a2.emas_hitam|.5
senar|Senar Cahaya|malam|a2.senar|.5
ubur|Ubur-Ubur|malam|a4.ubur|.6
jamur|Jamur Bercahaya|malam|a4.jamur|.6
lorong_neon|Lorong Neon|malam|a6.lorong_neon|.7
tabung_neon|Batang Neon|malam|a10.tabung_neon|.8
fajar_gelap|Bara|malam|fajar_gelap|0
gerhana|Gerhana|malam|gerhana|.4
lubang_hitam|Lubang Hitam|angkasa|lubang_hitam|.2
bulan|Permukaan Bulan|angkasa|a5.bulan|0
planet|Planet Bercincin|angkasa|a5.planet|.3
nebula|Nebula|angkasa|nebula|0
aurora|Aurora|angkasa|aurora|.2
bima_sakti|Bima Sakti|angkasa|bima_sakti|0
meteor|Hujan Meteor|angkasa|meteor|0
paus|Paus Bintang|angkasa|paus|0
astronot|Memancing Bintang|angkasa|a9.astronot|.3
sabit|Bulan Mimpi|lucu|a4.sabit|0
kucing|Kucing Oren|lucu|a8.kucing|0
bebek|Bebek Karet|lucu|a9.bebek|0
kaktus|Tiga Kaktus|lucu|a4.kaktus|0
hati|Balon Hati|lucu|a4.hati|0
es_lilin|Es Lilin|lucu|a9.es_lilin|0
kapal_kertas|Kapal Kertas|lucu|a5.kapal_kertas|0
kupu|Kupu-Kupu Kertas|lucu|a10.kupu|0
kopi|Kopi Pagi|lucu|a10.kopi|0
payung|Payung Gerimis|lucu|a10.payung|0
girih|Kisi Bintang|islami|a6.girih|.2
lentera|Lentera Ramadan|islami|a6.lentera|.6
lorong|Lorong Cahaya|islami|a3.lorong|.6
aura_senja|Senja Halus|warna|aura_senja|0
aura_laut|Laut Halus|warna|aura_laut|0
aura_ungu|Ungu Halus|warna|aura_ungu|0
aura_hijau|Hijau Halus|warna|aura_hijau|0
kaca_garis|Kaca Bergaris|warna|kaca_garis|0
tinta|Tinta Mengalir|warna|tinta|0
marmer|Marmer Emas|warna|marmer|0
akik|Batu Akik|warna|akik|0
garis_angin|Arah Angin|warna|garis_angin|0
kota|Hujan di Kota|kota|a6.kota|.6
jalan|Jalan Berkelok|kota|a6.jalan|.6
kota_senja|Kota Senja|kota|kota_senja|0
jendela_hujan|Jendela Hujan|kota|jendela_hujan|0
kembang_api|Kembang Api|kota|kembang_api|0
retro|Matahari Retro|kota|retro|0
tangga_putar|Tangga Melingkar|kota|a8.tangga_putar|.4
teras_pastel|Teras Pastel|kota|a8.teras_pastel|0
'''
D = [dict(zip(('id', 'nama', 'kol', 'sumber', 'kilau'), b.split('|'))) for b in T.strip().split('\n')]
for d in D: d['kilau'] = float(d['kilau'])
assert len(D) == 100 == len({d['id'] for d in D}) == len({d['nama'] for d in D})
