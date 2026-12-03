# Usulan verifikasi batch 2 (dicek Claude terhadap sumber resmi, belum direview)

Batch 1 (10 pasal) sudah di-approve; isinya ada di git history file ini.

Sumber berlaku: UU HPP mengubah UU PPh Pasal 4, 6, 7, 9, 11, 11A, 17, 18, 32A, 32C; Perppu 2/2022 mengubah
UU PPh Pasal 2 dan 26 serta UU KUP Pasal 9, 11, 15, 17B, 19, 27B. Jadi PPh 4 dari HPP, PPh 14/21/25 dari
UU 36/2008, dan KUP 3/7/28 dari UU 28/2007 adalah teks terakhir.

Setiap pasal: sumber yang dicek, alasan, lalu diff per kata (`[-lama-]` `{+baru+}`).
Kalau setuju, bilang pasal mana yang di-approve; baru setelah itu `verified=true` diisi.

## UU-PPh:4
Dicek: UU 7/2021 (HPP) hlm. 35-45, scan

- struktur: ~40 penanda hilang atau nyasar; dipulihkan: ayat (1) huruf d, e, f, h; ayat (3) huruf d, e, f, l-p; ayat (3) huruf f angka 2-8 dan butir a), b), c) di dalamnya; (1d) ke baris sendiri
- hapus sisa nomor halaman/catchword: 'e f', '_4t_', '3 4', '5 6', '7 8'
- OCR: pufl -> pun, persekutllan -> persekutuan, 3oo/o -> 30%, saharn -> saham, pisangan -> pasangan, rnenengah -> menengah, danf atau -> dan/atau, (ld) -> (1d), 'Penghindaran pajak' -> 'Penghindaran Pajak'
- kalimat penutup ayat (2) ('yang diatur dalam ...') dan ayat (3) huruf a ('sepanjang ...') dipisah ke baris sendiri, sesuai scan
- isi kata lainnya sudah sama dengan scan; ayat (3) berakhir di huruf p

```diff
(1) Yang menjadi objek pajak adalah penghasilan, yaitu setiap tambahan kemampuan ekonomis yang diterima atau diperoleh Wajib Pajak, baik yang berasal dari Indonesia maupun dari luar Indonesia, yang dapat dipakai untuk konsumsi atau untuk menambah kekayaan Wajib Pajak yang bersangkutan, dengan nama dan dalam bentuk apa [-pufl,-]{+pun,+}  termasuk:
a. penggantian atau imbalan berkenaan dengan pekerjaan atau jasa yang diterima atau diperoleh termasuk gaji, upah, tunjangan, honorarium, komisi, bonus, gratifikasi, uang pensiun, atau imbalan dalam bentuk lainnya termasuk natura dan/atau kenikmatan, kecuali ditentukan lain dalam Undang-Undang ini;
b. hadiah dari undian atau pekerjaan atau kegiatan, dan penghargaan;
c. laba usaha;{+d.+}  keuntungan karena penjualan atau karena pengalihan harta termasuk:
1. keuntungan karena pengalihan harta kepada perseroan, persekutuan, dan badan lainnya sebagai pengganti saham atau penyertaan modal;
2. keuntungan karena pengalihan harta kepada pemegang saham, sekutu, atau anggota yang diperoleh perseroan, [-persekutllan,-]{+persekutuan,+}  dan badan lainnya;
3. keuntungan karena likuidasi, penggabungan, peleburan, pemekaran, pemecahan, pengambilalihan usaha, atau reorganisasi dengan nama dan dalam bentuk apa pun;
4. keuntungan karena pengalihan harta berupa hibah, bantuan, atau sumbangan, kecuali yang diberikan kepada keluarga sedarah dalam garis keturunan lurus satu derajat dan badan keagamaan, badan pendidikan, badan sosial termasuk yayasan, koperasi, atau orang pribadi yang menjalankan usaha mikro dan kecil, sepanjang tidak ada hubungan dengan usaha, pekerjaan, kepemilikan, atau penguasaan di antara pihak-pihak yang bersangkutan; dan
5. keuntungan karena penjualan atau pengalihan sebagian atau seluruh hak penambangan, tanda turut serta dalam pembiayaan, atau permodalan dalam perusahaan pertambangan;{+e.+}  penerimaan kembali pembayaran pajak yang telah dibebankan sebagai biaya dan pembayaran tambahan pengembalian pajak;{+f.+}  bunga termasuk premium, diskonto, dan imbalan karena jaminan pengembalian utang;[-e f-] 
g. dividen dengan nama dan dalam bentuk apapun, termasuk dividen dari perusahaan asuransi kepada pemegang polis;[-h-]{+h.+}  royalti atau imbalan atas penggunaan hak;
i. sewa dan penghasilan lain sehubungan dengan penggunaan harta;
j. penerimaan atau perolehan pembayaran berkala;
k. keuntungan karena pembebasan utang, kecuali sampai dengan jumlah tertentu yang ditetapkan dengan Peraturan Pemerintah;
l. keuntungan selisih kurs mata uang asing;
m. selisih lebih karena penilaian kembali aktiva;
n. premi asuransi;
o. iuran yang diterima atau diperoleh perkumpulan dari anggotanya yang terdiri dari Wajib Pajak yang menjalankan usaha atau pekerjaan bebas;
p. tambahan kekayaan neto yang berasal dari penghasilan yang belum dikenakan pajak;
q. penghasilan dari usaha berbasis syariah;
r. imbalan bunga sebagaimana dimaksud dalam Undang-Undang yang mengatur mengenai ketentuan umum dan tata cara perpajakan; dan
s. surplus Bank Indonesia.
(1a) Dikecualikan dari ketentuan sebagaimana dimaksud pada ayat (1), warga negara asing yang telah menjadi subjek pajak dalam negeri dikenai Pajak Penghasilan hanya atas penghasilan yang diterima atau diperoleh dari Indonesia dengan ketentuan:
a. memiliki keahlian tertentu sesuai dengan ketentuan peraturan perundang-undangan; dan
b. berlaku selama 4 (empat) tahun pajak yang dihitung sejak menjadi subjek pajak dalam negeri.
(1b) Termasuk dalam pengertian penghasilan yang diterima atau diperoleh dari Indonesia sebagaimana dimaksud pada ayat (1a) berupa penghasilan yang diterima atau diperoleh warga negara asing sehubungan dengan pekerjaan, jasa, atau kegiatan di Indonesia dengan nama dan dalam bentuk apapun yang dibayarkan di luar Indonesia.
(1c) Ketentuan sebagaimana dimaksud pada ayat (1a) tidak berlaku terhadap warga negara asing yang memanfaatkan Persetujuan Penghindaran [-pajak-]{+Pajak+}  Berganda antara pemerintah Indonesia dan pemerintah negara mitra atau yurisdiksi mitra Persetujuan Penghindaran Pajak Berganda tempat warga negara asing memperoleh penghasilan dari luar Indonesia.[-(ld)-]{+(1d)+}  Dihapus.
(2) Penghasilan di bawah ini dapat dikenai pajak bersifat final:
a. penghasilan berupa bunga deposito dan tabungan lainnya, bunga obligasi dan surat utang negara, bunga atau diskonto surat berharga jangka pendek yang diperdagangkan di pasar uang, dan bunga simpanan yang dibayarkan oleh koperasi kepada anggota koperasi orang pribadi;
b. penghasilan berupa hadiah undian;
c. penghasilan dari transaksi saham dan sekuritas lainnya, transaksi derivatif yang diperdagangkan di bursa, dan transaksi penjualan saham atau pengalihan penyertaan modal pada perusahaan pasangannya yang diterima oleh perusahaan modal ventura;
d. penghasilan dari transaksi pengalihan harta berupa tanah dan/atau bangunan, usaha jasa konstruksi, usaha real estat, dan persewaan tanah dan/atau bangunan; dan
e. penghasilan tertentu lainnya, termasuk penghasilan dari usaha yang diterima atau diperoleh Wajib Pajak yang memiliki peredaran bruto tertentu,[--]{++} yang diatur dalam atau berdasarkan Peraturan Pemerintah.
(3) Yang dikecualikan dari objek pajak adalah:
a. 1. bantuan atau sumbangan, termasuk zakat, infak, dan sedekah yang diterima oleh badan amil zakat atau lembaga amil zakat yang dibentuk atau disahkan oleh pemerintah dan yang diterima oleh penerima zakat yang berhak atau sumbangan keagamaan yang sifatnya wajib bagi pemeluk agama yang diakui di Indonesia, yang diterima oleh lembaga keagamaan yang dibentuk atau disahkan oleh pemerintah dan yang diterima oleh penerima sumbangan yang berhak, yang ketentuannya diatur dengan atau berdasarkan Peraturan Pemerintah; dan
2. harta hibahan yang diterima oleh keluarga sedarah dalam garis keturunan lurus satu derajat, badan keagamaan, badan pendidikan, badan sosial termasuk yayasan, koperasi, atau orang pribadi yang menjalankan usaha mikro dan kecil,[--]{++} sepanjang tidak ada hubungan dengan usaha, pekerjaan, kepemilikan, atau penguasaan di antara pihak-pihak yang bersangkutan;
b. warisan;
c. harta termasuk setoran tunai yang diterima oleh badan sebagaimana dimaksud dalam Pasal 2 ayat (1) huruf b sebagai pengganti saham atau sebagai pengganti penyertaan modal;{+d.+}  penggantian atau imbalan sehubungan dengan pekerjaan atau jasa yang diterima atau diperoleh dalam bentuk natura dan/atau kenikmatan, meliputi:
1. makanan, bahan makanan, bahan minuman, [-danf atau-]{+dan/atau+}  minuman bagi seluruh pegawai;
2. natura dan/atau kenikmatan yang disediakan di daerah tertentu;
3. natura dan/atau kenikmatan yang harus disediakan oleh pemberi kerja dalam pelaksanaan pekerjaan;
4. natura dan/atau kenikmatan yang bersumber atau dibiayai Anggaran Pendapatan dan Belanja Negara, Anggaran Pendapatan dan Belanja Daerah, dan/atau Anggaran Pendapatan dan Belanja Desa; atau
5. natura dan/atau kenikmatan dengan jenis dan/atau batasan tertentu;{+e.+}  pembayaran dari perusahaan asuransi karena kecelakaan, sakit, atau karena meninggalnya orang yang tertanggung, dan pembayaran asuransi beasiswa;{+f.+}  dividen atau penghasilan lain dengan ketentuan sebagai berikut:
1. dividen yang berasal dari dalam negeri yang diterima atau diperoleh Wajib Pajak:[--]{++} a) orang pribadi dalam negeri sepanjang dividen tersebut diinvestasikan di wilayah Negara Kesatuan Republik Indonesia dalam jangka waktu tertentu; dan/atau[--]{++} b) badan dalam negeri;[-e f. _4t_ 2-]{+2.+}  dividen yang berasal dari luar negeri dan penghasilan setelah pajak dari suatu bentuk usaha tetap di luar negeri yang diterima atau diperoleh Wajib Pajak badan dalam negeri atau Wajib Pajak orang pribadi dalam negeri, sepanjang diinvestasikan atau digunakan untuk mendukung kegiatan usaha lainnya di wilayah Negara Kesatuan Republik Indonesia dalam jangka waktu tertentu, dan memenuhi persyaratan berikut:[--]{++} a) dividen dan penghasilan setelah pajak yang diinvestasikan tersebut paling sedikit sebesar 30% (tiga puluh persen) dari laba setelah pajak; atau[--]{++} b) dividen yang berasal dari badan usaha di luar negeri yang sahamnya tidak diperdagangkan di bursa efek diinvestasikan di Indonesia sebelum Direktur Jenderal Pajak menerbitkan surat ketetapan pajak atas dividen tersebut sehubungan dengan penerapan Pasal 18 ayat (2) Undang-Undang ini;{+3.+}  dividen yang berasal dari luar negeri sebagaimana dimaksud pada angka 2 merupakan:[--]{++} a) dividen yang dibagikan berasal dari badan usaha di luar negeri yang sahamnya diperdagangkan di bursa efek; atau[--]{++} b) dividen yang dibagikan berasal dari badan usaha di luar negeri yang sahamnya tidak diperdagangkan di bursa efek sesuai dengan proporsi kepemilikan saham;[-3 4-]{+4.+}  dalam hal dividen sebagaimana dimaksud pada angka 3 huruf b) dan penghasilan setelah pajak dari suatu bentuk usaha tetap di luar negeri sebagaimana dimaksud pada angka 2 diinvestasikan di wilayah Negara Kesatuan Republik Indonesia kurang dari 30% (tiga puluh persen) dari jumlah laba setelah pajak sebagaimana dimaksud pada angka 2 huruf a) berlaku ketentuan:[--]{++} a) atas dividen dan penghasilan setelah pajak yang diinvestasikan tersebut, dikecualikan dari pengenaan Pajak Penghasilan;[--]{++} b) atas selisih dari [-3oo/o-]{+30%+}  (tiga puluh persen) laba setelah pajak dikurangi dengan dividen dan/atau penghasilan setelah pajak yang diinvestasikan sebagaimana dimaksud pada huruf a) dikenai Pajak Penghasilan; dan[--]{++} c) atas sisa laba setelah pajak dikurangi dengan dividen dan/atau penghasilan setelah pajak yang diinvestasikan sebagaimana dimaksud pada huruf a) serta atas selisih sebagaimana dimaksud pada huruf b), tidak dikenai Pajak Penghasilan;{+5.+}  dalam hal dividen sebagaimana dimaksud pada angka 3 huruf b dan penghasilan setelah pajak dari suatu bentuk usaha tetap di luar negeri sebagaimana dimaksud pada angka 2, diinvestasikan di wilayah Negara Kesatuan Republik Indonesia sebesar lebih dari 30% (tiga puluh persen) dari jumlah laba setelah pajak sebagaimana dimaksud pada angka 2 huruf a) berlaku ketentuan:[--]{++} a) atas dividen dan penghasilan setelah pajak yang diinvestasikan tersebut dikecualikan dari pengenaan Pajak Penghasilan; dan[-5 6-]{++} b) atas sisa laba setelah pajak dikurangi dengan dividen dan/atau penghasilan setelah pajak yang diinvestasikan sebagaimana dimaksud pada huruf a), tidak dikenai Pajak Penghasilan;{+6.+}  dalam hal dividen yang berasal dari badan usaha di luar negeri yang sahamnya tidak diperdagangkan di bursa efek diinvestasikan di Indonesia setelah Direktur Jenderal Pajak menerbitkan surat ketetapan pajak atas dividen tersebut sehubungan dengan penerapan Pasal 18 ayat (2) Undang-Undang ini, dividen dimaksud tidak dikecualikan dari pengenaan Pajak Penghasilan sebagaimana dimaksud pada angka 2;{+7.+}  pengenaan Pajak Penghasilan atas penghasilan dari luar negeri tidak melalui bentuk usaha tetap yang diterima atau diperoleh Wajib Pajak badan dalam negeri atau Wajib Pajak orang pribadi dalam negeri dikecualikan dari pengenaan Pajak Penghasilan dalam hal penghasilan tersebut diinvestasikan di wilayah Negara Kesatuan Republik Indonesia dalam jangka waktu tertentu dan memenuhi persyaratan berikut:[--]{++} a) penghasilan berasal dari usaha aktif di luar negeri; dan[--]{++} b) bukan penghasilan dari perusahaan yang dimiliki di luar negeri;{+8.+}  pajak atas penghasilan yang telah dibayar atau terutang di luar negeri atas penghasilan sebagaimana dimaksud pada angka 2 dan angka 7, berlaku ketentuan:[--]{++} a) tidak dapat diperhitungkan dengan Pajak Penghasilan yang terutang;[--]{++} b) tidak dapat dibebankan sebagai biaya atau pengurang penghasilan; dan/atau[--]{++} c) tidak dapat dimintakan pengembalian kelebihan pembayaran pajak;[-7 8-] 
9. dalam hal Wajib Pajak tidak menginvestasikan penghasilan dalam jangka waktu tertentu sebagaimana dimaksud pada angka 2 dan angka 7, berlaku ketentuan:[--]{++} a) penghasilan dari luar negeri tersebut merupakan penghasilan pada tahun pajak diperoleh; dan[--]{++} b) Pajak atas penghasilan yang telah dibayar atau terutang di luar negeri atas penghasilan tersebut merupakan kredit pajak sebagaimana dimaksud dalam Pasal 24 Undang-Undang ini;
10. dihapus;
g. iuran yang diterima atau diperoleh dana pensiun yang pendiriannya telah disahkan Otoritas Jasa Keuangan, baik yang dibayar oleh pemberi kerja maupun pegawai;
h. penghasilan dari modal yang ditanamkan oleh dana pensiun sebagaimana dimaksud pada huruf g, dalam bidang-bidang tertentu;
i. bagian laba atau sisa hasil usaha yang diterima atau diperoleh anggota dari koperasi, perseroan komanditer yang modalnya tidak terbagi atas [-saharn-saham,-]{+saham-saham,+}  persekutuan, perkumpulan, firma, dan kongsi, termasuk pemegang unit penyertaan kontrak investasi kolektif;
j. dihapus;
k. penghasilan yang diterima atau diperoleh perusahaan modal ventura berupa bagian laba dari badan pasangan usaha yang didirikan dan menjalankan usaha atau kegiatan di Indonesia, dengan syarat badan [-pisangan-]{+pasangan+}  usaha tersebut:
1. merupakan perusahaan mikro, kecil [-rnenengah,-]{+menengah,+}  atau yang menjalankan kegiatan dalam sektor-sektor usaha yang diatur dengan atau berdasarkan Peraturan Menteri Keuangan; dan
2. sahamnya tidak diperdagangkan di bursa efek di Indonesia;{+l.+}  beasiswa yang memenuhi persyaratan tertentu;{+m.+}  sisa lebih yang diterima atau diperoleh badan atau lembaga nirlaba yang bergerak dalam bidang pendidikan dan/atau bidang penelitian dan pengembangan, yang telah terdaftar pada instansi yang membidanginya, yang ditanamkan kembali dalam bentuk sarana dan prasarana kegiatan pendidikan dan/atau penelitian dan pengembangan, dalam jangka waktu paling lama 4 (empat) tahun sejak diperolehnya sisa lebih tersebut;{+n.+}  bantuan atau santunan yang dibayarkan oleh Badan Penyelenggara Jaminan Sosial kepada Wajib Pajak tertentu;{+o.+}  dana setoran Biaya Penyelenggaraan Ibadah Haji (BPIH) dan/atau BPIH khusus, dan penghasilan dari pengembangan keuangan haji dalam bidang atau instrumen keuangan tertentu, diterima Badan Pengelola Keuangan Haji (BPKH); dan{+p.+}  sisa lebih yang diterima/diperoleh badan atau lembaga sosial dan/atau keagamaan yang terdaftar pada instansi yang membidanginya, yang ditanamkan kembali dalam bentuk sarana dan prasarana sosial dan keagamaan dalam jangka waktu paling lama 4 (empat) tahun sejak diperolehnya sisa lebih tersebut, atau ditempatkan sebagai dana abadi.
```

## UU-PPh:25
Dicek: UU 36/2008 hlm. 33-34, teks digital

- kata per kata sudah sama dengan PDF; satu perbaikan struktur: 'dibagi 12 (dua belas) ...' adalah penutup ayat (1), bukan bagian huruf b

```diff
(1) Besarnya angsuran pajak dalam tahun pajak berjalan yang harus dibayar sendiri oleh Wajib Pajak untuk setiap bulan adalah sebesar Pajak Penghasilan yang terutang menurut Surat Pemberitahuan Tahunan Pajak Penghasilan tahun pajak yang lalu dikurangi dengan:
a. Pajak Penghasilan yang dipotong sebagaimana dimaksud dalam Pasal 21 dan Pasal 23 serta Pajak Penghasilan yang dipungut sebagaimana dimaksud dalam Pasal 22; dan
b. Pajak Penghasilan yang dibayar atau terutang di luar negeri yang boleh dikreditkan sebagaimana dimaksud dalam Pasal 24,[--]{++} dibagi 12 (dua belas) atau banyaknya bulan dalam bagian tahun pajak.
(2) Besarnya angsuran pajak yang harus dibayar sendiri oleh Wajib Pajak untuk bulan-bulan sebelum Surat Pemberitahuan Tahunan Pajak Penghasilan disampaikan sebelum batas waktu penyampaian Surat Pemberitahuan Tahunan Pajak Penghasilan sama dengan besarnya angsuran pajak untuk bulan terakhir tahun pajak yang lalu.
(3) Dihapus.
(4) Apabila dalam tahun pajak berjalan diterbitkan surat ketetapan pajak untuk tahun pajak yang lalu, besarnya angsuran pajak dihitung kembali berdasarkan surat ketetapan pajak tersebut dan berlaku mulai bulan berikutnya setelah bulan penerbitan surat ketetapan pajak.
(5) Dihapus.
(6) Direktur Jenderal Pajak berwenang untuk menetapkan penghitungan besarnya angsuran pajak dalam tahun pajak berjalan dalam hal-hal tertentu, sebagai berikut:
a. Wajib Pajak berhak atas kompensasi kerugian;
b. Wajib Pajak memperoleh penghasilan tidak teratur;
c. Surat Pemberitahuan Tahunan Pajak Penghasilan tahun yang lalu disampaikan setelah lewat batas waktu yang ditentukan;
d. Wajib Pajak diberikan perpanjangan jangka waktu penyampaian Surat Pemberitahuan Tahunan Pajak Penghasilan;
e. Wajib Pajak membetulkan sendiri Surat Pemberitahuan Tahunan Pajak Penghasilan yang mengakibatkan angsuran bulanan lebih besar dari angsuran bulanan sebelum pembetulan; dan
f. terjadi perubahan keadaan usaha atau kegiatan Wajib Pajak.
(7) Menteri Keuangan menetapkan penghitungan besarnya angsuran pajak bagi:
a. Wajib Pajak baru;
b. bank, badan usaha milik negara, badan usaha milik daerah, Wajib Pajak masuk bursa, dan Wajib Pajak lainnya yang berdasarkan ketentuan peraturan perundang-undangan harus membuat laporan keuangan berkala; dan
c. Wajib Pajak orang pribadi pengusaha tertentu dengan tarif paling tinggi 0,75% (nol koma tujuh puluh lima persen) dari peredaran bruto.
(8) Wajib Pajak orang pribadi dalam negeri yang tidak memiliki Nomor Pokok Wajib Pajak dan telah berusia 21 (dua puluh satu) tahun yang bertolak ke luar negeri wajib membayar pajak yang ketentuannya diatur dengan Peraturan Pemerintah.
(8a) Ketentuan sebagaimana dimaksud pada ayat (8) berlaku sampai dengan tanggal 31 Desember 2010.
(9)  Dihapus.
```

## Dicek, teks tidak perlu diubah (approve = langsung verified)

- **UU-KUP:3**: UU 28/2007 hlm. 10-12, teks digital: sama kata per kata, ayat (1)-(8) lengkap
- **UU-KUP:7**: UU 28/2007 hlm. 14-15, teks digital: sama kata per kata, ayat (1)-(2) lengkap
- **UU-KUP:28**: UU 28/2007 hlm. 42-43, teks digital: sama kata per kata, ayat (1)-(12) lengkap
- **UU-PPh:21**: UU 36/2008 hlm. 27-28, teks digital: sama kata per kata, ayat (1)-(8) lengkap
- **UU-PPh:14**: sudah dicek di batch 1, tidak perlu diubah
- **PMK-168-2023:12**: sudah dicek di batch 1, tidak perlu diubah
