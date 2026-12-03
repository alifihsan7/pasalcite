# Real-user questions: selection log

Read on 2026-12-03 from the Ortax forum, topic PPh Orang Pribadi
(`https://forum.ortax.org/?topik=194`), pages 1-8 in default order, following [PROTOCOL.md](PROTOCOL.md).
The stop rule (40 included) was reached at listing position 66. Positions 67-80 were fetched in the same
batch but not considered.

Each page also shows four "Diskusi Pilihan" threads in a sidebar (PPN topics, the same on every page). They are
not part of the topic listing and were not counted.

Drafts: [drafts.jsonl](drafts.jsonl), ids r001-r040, all `split: "test"`, `source: "real"`.

## Decisions taken while reading

The protocol did not cover these cases. Each rule below was applied to every post from the point it came up.

- `scope`: the post fails the include rule because it is a company's question (payroll, withholding by a
  company, corporate capital). This code was not in the protocol's exclude list.
- `app` also covers questions whose core is which form, attachment, field or column of the SPT or a bukti
  potong to use, the same as a question about how to click through Coretax.
- For two posts (positions 17 and 76) the first reply was seen by accident when fetching the full post text.
  For position 17 the gold answer was still written from the corpus only. Position 76 was not used.
- Place names were removed, except "Jakarta" in r010, where the NPPN rate depends on the region. Brand and
  example business names were removed.

## Result

40 included: 27 unanswerable (68%), 7 factual, 5 multi-pasal, 1 calculation. The unanswerable share is far
above the ~15% of the rest of the eval set. It is kept as found, as the protocol says, and test results
are reported separately for `source: "real"`.

## Log

| pos | date | title (shortened) | decision |
|---|---|---|---|
| 1 | 2026-07-30 | Pajak UMKM suami istri | r001 unanswerable |
| 2 | 2026-07-06 | Interpretasi Pasal 8 ayat (1) UU PPh | r002 unanswerable |
| 3 | 2026-06-29 | Telat pengajuan NPPN 2025 | `advice`: asks for a bookkeeping template |
| 4 | 2026-03-11 | Pegawai tetap + freelance | `app`: which Coretax attachment |
| 5 | 2026-02-10 | Lebih bayar karena PPh 23 | `advice`: "sarannya gimana" |
| 6 | 2026-01-25 | PPh KB Coretax atas cashback | r003 factual |
| 7 | 2025-11-13 | NPWP WNI & WNA | r004 unanswerable |
| 8 | 2025-10-09 | Suami istri gabung, NPWP masih aktif | r005 unanswerable |
| 9 | 2025-10-02 | PPh 29 di daftar utang | `app`: which SPT field |
| 10 | 2025-09-29 | Perlu hapus NPWP istri | r006 unanswerable |
| 11 | 2025-08-14 | PPh dengan NPPN | r007 factual |
| 12 | 2025-07-18 | PPh 21 insentif siswa magang | `scope`: company withholding |
| 13 | 2025-05-07 | 2 bukti potong dari 2 pemberi kerja | `app`: content of the BPA1 form |
| 14 | 2025-03-25 | Hadiah saham dari emiten | r008 unanswerable (corpus has only the general definition of income; no threshold, no reporting rule) |
| 15 | 2025-02-03 | NPWP NE | r009 unanswerable |
| 16 | 2025-01-23 | Tarif NPPN di Jakarta | r010 unanswerable |
| 17 | 2025-01-22 | Cara hitung NPPN | r011 calculation, trimmed to checking the calculation |
| 18 | 2025-01-21 | NPWP istri gabung suami | r012 multi-pasal |
| 19 | 2025-01-07 | PPh UMKM diperpanjang, pengajuan SK | r013 factual |
| 20 | 2025-01-04 | Omzet di atas ketentuan di tahun ke-7 | `unverified`: needs PP-55-2022:61 |
| 21 | 2025-01-03 | PTKP istri UMKM, suami tidak bekerja | r014 unanswerable |
| 22 | 2024-12-23 | Batas waktu PPh UMKM | `unverified`: needs PP-55-2022:69 |
| 23 | 2024-12-21 | Pajak OP UMKM di 2025 | r015 multi-pasal, trimmed to "per tahun atau tiap bulan" |
| 24 | 2024-11-19 | Penghasilan sewaktu jadi TKI | r016 unanswerable |
| 25 | 2024-11-13 | Pemberian cuma-cuma / insentif | `facts`: giver and receiver unclear |
| 26 | 2024-11-11 | AR meminta mutasi rekening pribadi | r017 unanswerable |
| 27 | 2024-11-10 | Penjualan tas branded milik pribadi | r018 factual |
| 28 | 2024-11-06 | Dana hibah orang tua lalu dipinjamkan | `app`: how to fill the SPT |
| 29 | 2024-10-30 | Sound engineer | `facts`: employee or freelance not given |
| 30 | 2024-10-29 | Pengembalian modal disetor | `scope`: company |
| 31 | 2024-10-23 | PPh atas sponsorship | `scope`: company withholding |
| 32 | 2024-10-17 | Status SPLN WNI di luar negeri | r019 unanswerable |
| 33 | 2024-10-01 | KLU konter pulsa | r020 unanswerable |
| 34 | 2024-09-16 | Pinjaman antar saudara | r021 unanswerable |
| 35 | 2024-09-09 | NPWP jabatan, isi SPT | `app`: what to fill in the SPT |
| 36 | 2024-08-26 | SPT dokter ditolak, 1770S vs 1770 | `app`: which form |
| 37 | 2024-08-25 | KLU 58200 tarif norma 0% | r022 unanswerable |
| 38 | 2024-08-18 | SP2DK bagi WPOP | r023 unanswerable |
| 39 | 2024-08-07 | Input warisan di SPT | `app`: how to fill the SPT |
| 40 | 2024-07-30 | Usaha istri final atau tidak | `duplicate` of position 18 (r012) |
| 41 | 2024-07-06 | OP pembukuan memotong PPh 21 | r024 factual, first of two questions |
| 42 | 2024-07-01 | Kode objek PPh 23 | r025 unanswerable |
| 43 | 2024-06-13 | Kode error e-billing | `app` |
| 44 | 2024-05-20 | Sewa alat dokter di rumah sakit | `scope`: company |
| 45 | 2024-05-02 | KLU penjual gorengan | r026 unanswerable |
| 46 | 2024-05-02 | KLU penjual gorengan | `duplicate` of position 45 |
| 47 | 2024-04-16 | Pegawai dan pekerjaan bebas | r027 multi-pasal, first of two questions |
| 48 | 2024-03-28 | Reinvestasi dividen | `unverified`: needs PP-55-2022:9-10 |
| 49 | 2024-03-27 | KLU sewa rumah | r028 unanswerable |
| 50 | 2024-03-23 | Penghasilan lain dari 1721-VI | `app`: which column |
| 51 | 2024-03-20 | Penghasilan sewa kendaraan di 1770 | `app`: which section |
| 52 | 2024-03-12 | Pembelian e-meterai | r029 unanswerable |
| 53 | 2024-03-06 | Lupa setor PPh final sewa | r030 factual |
| 54 | 2024-03-05 | SPT 2023, NPWP baru 2024 | r031 unanswerable |
| 55 | 2024-03-01 | Keuntungan jual emas | `duplicate` of position 27 (gain on selling a personal asset) |
| 56 | 2024-02-28 | Omzet di atas 4,8 miliar | r032 multi-pasal |
| 57 | 2024-02-27 | Lebih bayar dari imbal hasil investasi | r033 unanswerable |
| 58 | 2024-02-25 | Bunga pinjaman dan sewa | r034 unanswerable |
| 59 | 2024-02-08 | Agency perseorangan | r035 unanswerable, first of three questions |
| 60 | 2024-02-06 | Pekerja lintas negara | r036 unanswerable |
| 61 | 2024-02-04 | PPh atas dividen | r037 multi-pasal |
| 62 | 2024-01-31 | Warisan dari luar negeri | r038 factual |
| 63 | 2024-01-26 | Tidak bisa pilih pencatatan | `app` |
| 64 | 2024-01-25 | Jual beli emas sesama OP | r039 unanswerable, first of two questions |
| 65 | 2024-01-21 | PPh 21 atas kompensasi | `scope`: payroll classification |
| 66 | 2024-01-17 | KLU konsultan pajak | r040 unanswerable |
