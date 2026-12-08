# Bedah Lengkap RDK03 — “All in One Bitcoin Private Key Database”

- Penulis: brader, untuk Andi (deyman12)
- Tanggal riset: 9 Desember 2026 (WIB)
- Sumber pemicu: video 5 menit, 9 screenshot, caption fitur, dan thread komentar Facebook dari akun Ahmad Raj / RDK03 yang dikirim Andi
- Status dokumen: analisis riset keamanan. Bukan panduan mengambil dana orang lain.
- Batas etika dokumen ini: semua eksperimen yang dirujuk adalah eksperimen pada wallet sintetis milik sendiri, testnet/regtest, wallet milik sendiri yang direcovery, audit dengan izin, atau tantangan yang memang sengaja dibuat sebagai hadiah oleh penciptanya (Bitcoin Puzzle).

## Daftar isi (daftar terstruktur, bukan tabel)

- Bagian 0 — Kesimpulan eksekutif
- Bagian 1 — Apa sebenarnya yang dibuat Ahmad Raj
- Bagian 2 — Membaca video dan screenshot frame demi frame
- Bagian 3 — Membaca thread komentar: klaim vs realita
- Bagian 4 — Fondasi teknis: private key, secp256k1, address, WIF
- Bagian 5 — Mitos “database semua private key”
- Bagian 6 — Matematika kemustahilan brute force acak
- Bagian 7 — Bedah topik: Randstorm
- Bagian 8 — Bedah topik: Bitcoin Puzzle (1000 BTC Challenge)
- Bagian 9 — Bedah topik: Brainwallet dan passphrase finder
- Bagian 10 — Bedah topik: Milk Sad, Trust Wallet, dan keruntuhan entropy 32-bit lainnya
- Bagian 11 — Bedah topik: Master seed deterministik non-mnemonic buatan dev
- Bagian 12 — Bedah topik: ECDSA nonce reuse, R/S/Z/K, lattice, polynonce
- Bagian 13 — Bedah topik: WIF recovery (karakter hilang)
- Bagian 14 — Bedah topik: Seed phrase / mnemonic recovery dan “lottery”
- Bagian 15 — Bedah topik: Vanity address, burn address, solo mining, BTC500
- Bagian 16 — Bedah topik: Scanner kerentanan transaksi (vulnerability scanner)
- Bagian 17 — Bedah topik: Multi-chain finder (ETH, LTC, SOL, TRX, EVM)
- Bagian 18 — Direktori situs: directory key, puzzle, explorer, checker kerentanan
- Bagian 19 — Direktori generator wallet (yang aman, yang bersejarah rentan, yang sudah mati)
- Bagian 20 — Direktori tool open source yang nyata dipakai komunitas
- Bagian 21 — Direktori komunitas, forum, pool, dan peneliti
- Bagian 22 — Fenomena sweeper bot dan kenapa wallet lemah tidak pernah “menunggu” pemilik baru
- Bagian 23 — Penilaian: tool RDK03 nyata atau fiksi?
- Bagian 24 — Legalitas dan wilayah abu-abu (Indonesia dan umum)
- Bagian 25 — Apakah Ahmad Raj “crypto hunter”?
- Bagian 26 — Bisakah tool yang sama dibuat? Apa yang akan dan tidak akan kita buat
- Bagian 27 — Rencana lab forensik legal deyman12/crypto-forensics-lab
- Bagian 28 — Glosarium lengkap A–Z
- Bagian 29 — Sumber dan bacaan lanjutan
- Bagian 30 — Catatan ketidakpastian dan hal yang belum terverifikasi

---

## Bagian 0 — Kesimpulan eksekutif

- Ahmad Raj tidak memecahkan kriptografi Bitcoin. Kurva secp256k1 belum pecah, SHA-256 belum pecah, dan tidak ada database yang menyimpan semua private key.
- Yang dia lakukan adalah merakit ulang, menjadi satu paket Blogspot + beberapa program desktop, hampir semua teknik lama yang sudah dikenal publik untuk mencari **wallet yang cara pembuatannya lemah**:
  - private key bernilai kecil / berada di rentang yang diketahui (kasus khusus Bitcoin Puzzle),
  - private key yang berasal dari passphrase manusia (brainwallet),
  - private key yang dihasilkan PRNG rusak pada era tertentu (Randstorm 2011–2015, Milk Sad 2023, dan kasus sejenis),
  - private key dari master seed buatan sendiri yang pendek atau berpola,
  - private key yang bocor lewat tanda tangan ECDSA yang rusak (nonce reuse dan kebocoran sebagian nonce),
  - sisa-sisa format yang rusak sebagian dan masih bisa dilengkapi (WIF / mnemonic dengan sedikit karakter atau kata hilang — kasus recovery yang sah bila wallet itu milik sendiri).
- Semua teknik di atas nyata sebagai bidang riset. Tool-tool open source-nya nyata, komunitasnya nyata, korbannya di masa lalu juga nyata.
- Yang fiktif / menyesatkan adalah pembingkaiannya:
  - kesan bahwa ada “database lengkap” yang bisa dijelajahi sampai menemukan wallet siapa pun,
  - kesan bahwa scanning acak di browser (di video: sekitar 1.400–2.200 key/detik) punya peluang berarti,
  - fitur-fitur panggung seperti solo mining dari browser, “BTC 500 finder”, dan scanner polynonce sekali klik yang hasilnya jauh melampaui bukti yang ditampilkan,
  - pop-up “JACKPOT FOUND” yang tanpa konteks sangat mudah diproduksi dari key lemah yang sudah lama diketahui publik.
- Secara hukum: membuat dan mempelajari tool semacam ini untuk riset dan recovery milik sendiri umumnya sah. Menggunakannya untuk mengambil isi wallet orang lain — termasuk wallet lama / dormant — adalah pencurian dan akses ilegal, dan disclaimer “educational purposes only” tidak mengubah itu.
- Satu-satunya arena “berburu” di dokumen ini yang memang diundang pemilik dananya adalah Bitcoin Puzzle, karena penciptanya sengaja menaruh dana pada key yang sengaja diperkecil rentangnya sebagai tantangan publik.

## Bagian 1 — Apa sebenarnya yang dibuat Ahmad Raj

### 1.1 Produk utamanya: RDK03 Online (Blogspot)

- Nama yang dia pakai berganti-ganti di caption: “RDK03 Online All in One Bitcoin Private Key Database”, “Bitcoin Private Key Directory Database Recovery Suite”, “RDK03 BTC DATABASE PRO”.
- Hosting-nya Blogspot: domain yang terlihat di screenshot adalah `rdk03database.blogspot.com`, dengan halaman-halaman seperti:
  - `/p/bitcoin-signature-vulnerability-scanner.html`
  - `/p/randstorm-wallet-scanner.html`
  - halaman utama directory list di domain yang sama
- Aksesnya, menurut caption dia sendiri: “Online tool, akses via invite.” Artinya ini produk tertutup/terbatas yang dipasarkan, bukan riset terbuka.
- Isi situsnya adalah kumpulan tool JavaScript yang berjalan di browser pengunjung. Browser melakukan tiga pekerjaan:
  - menghasilkan kandidat private key (berurutan per halaman, acak, dari passphrase, dari timestamp, dari seed, dan sebagainya),
  - menurunkan kandidat itu menjadi beberapa format address,
  - menanyakan saldo address tersebut ke API blockchain publik pihak ketiga.

### 1.2 Daftar fitur yang dia klaim (gabungan semua caption)

- Online BTC analyzer tool
- All Bitcoin private key database dengan realtime balance (4 jenis address)
- Auto search wallet BTC yang memiliki balance
- Online Bitcoin Puzzle Solver (klaim “1000 BTC challenge, remains 903 BTC” — angka sisa ini konsisten dengan tracker publik Bitcoin Puzzle)
- Brain wallet passphrase finder
- Passphrase wordlist / dictionary support
- Bitcoin Vanity address search
- BTC 500 finder, “recover address berisi 500 BTC”
- Solo mining (full reward block)
- Bitcoin balance finder metode hexadecimal
- Solana seed phrase recovery
- Bitcoin TX signature RSZ generator
- Bitcoin Pubkey Coordinate X/Y extractor
- Bitcoin Pubkey to Addresses converter
- Bitcoin Private Key to Addresses converter
- Bitcoin Private key hex to WIF / WIF to hex
- Real time update pemenang mining
- Top 100 wallet dormant Bitcoin tertinggi
- Bitcoin Market Price & Cap update
- Auto stop balance detector
- Direct Passphrase search
- Bitcoin wallet vulnerability scanner
- ETH wallet finder
- LTC wallet finder
- SOL wallet finder
- TRX (Tron) wallet finder
- Big pop up notification
- EVM seed phrase recovery
- Custom range page scan
- Burn Address Maker
- Randstorm BTC wallet scanner
- RSZK calculator recover private key
- Reused R Calculator recover private key
- Seed Phrase balance finder (12 kata, 18 kata, 24 kata)
- Mnemonic lucky lottery
- Blogger / Blogspot theme / template (dia bahkan mencantumkan tema Blogspot itu sendiri sebagai “fitur” nomor 1 di salah satu update — petunjuk penting bahwa sebagian produk ini adalah *kemasan*)

### 1.3 Produk desktop pendampingnya

- **RDK03 Bitcoin Wallet Passphrase Balance Finder — Version 4**
  - Di screenshot: memindai wordlist `/home/ahmad/Desktop/hiper/hiper_part_095.txt`
  - Progres saat difoto: 439.125 dari 2.415.847 passphrase (18,2%), CPU 26,2%, wallet ber-balance ditemukan: 0
  - Pengaturan: bulk check maksimum 75 (keterangan “75 aka 300 address / request” — 75 kandidat × 4 format address), delay antar batch 1 detik, opsi auto-stop saat menemukan balance
  - Log menampilkan passphrase yang dicoba, private key hex hasil derivasinya, dan 4 address turunannya, semuanya 0.00000000 BTC pada contoh yang terlihat
- **RDK03 Deterministic Wallet Generator**
  - Menghasilkan wallet dari master seed hex non-mnemonic, jalur BIP32 / BIP44 / BIP49 / BIP84
  - Contoh di screenshot: master seed berpola `1111aaaaaa22222222bbbbbbbb33333333cccccccc` menghasilkan 40 address (10 per jalur), semua 0 BTC, disimpan plaintext ke `walletsaya.txt`
  - Dia sendiri menulis postingan terpisah yang menyadari jalur non-standar seperti ini bisa menjadi “jalur tersembunyi” yang justru bocor bila master seed-nya berada di bit kecil atau berpola
- **RDK03 WIF Recovery Tool — Enterprise Edition**
  - Memulihkan WIF dengan karakter hilang yang diganti wildcard `*`
  - Contoh di screenshot: pola dengan 3 karakter hilang ditemukan dalam mode sequential uncompressed pada 17,4 K/s; percobaan terpisah untuk 12 karakter hilang juga ditampilkan pernah dicoba
  - Hasil contoh disimpan ke `match.txt`, menampilkan WIF, hex, dan address target yang cocok
- **RDK03 BTC Key DB (aplikasi lokal, port 8888)**
  - Di screenshot pertama video: berjalan di `127.0.0.1:8888`, menampilkan directory per halaman dengan total balance halaman, tombol Start Page / End Page / Auto Range / Search Key (WIF/Hex) / Passphrase / Search Brain / Random Page, dan penanda “BALANCE FOUND”

### 1.4 Screenshot Guarda — perlu dibaca hati-hati

- Salah satu gambar menunjukkan wallet Guarda dengan total sekitar Rp 173.384.352,11.
- Rincian yang terlihat justru kecil dan sebagian tidak likuid: sekitar 9,01 TRX (±Rp 47 ribu), 3 USDT (±Rp 46 ribu), 2,2 POX (±Rp 28 ribu menurut harga tampil).
- Total rupiahnya didominasi penilaian koin-koin kecil. Gambar ini bukan bukti hasil buruan BTC, dan tidak ada address BTC yang ditunjukkan sebagai sumber dana tersebut.


---

## Bagian 2 — Membaca video dan screenshot frame demi frame

Video berdurasi sekitar 5 menit ini adalah tur fitur. Urutan yang terlihat:

- **Menit awal — Directory + Auto Start.** Daftar private key (WIF) di kolom kiri, legacy address di tengah, saldo di kanan. Auto Start mengganti halaman dengan kecepatan tampil sekitar 1.400–2.200 key/detik. Hampir semua saldo 0. Sesekali address dengan riwayat lama muncul.
- **Pop-up BALANCE FOUND.** Contoh: Legacy Address `16QaFeudRUt8NYy2yzjm3BMvG4xBbAsBFM`, balance 0.01033198 BTC, received sama 0.01033198 BTC, dengan tombol Copy Address / Copy Private Key. Total balance satu halaman penuh yang sedang dibuka: 0.20295256 BTC — artinya halaman itu memang halaman istimewa, bukan halaman acak biasa (lihat Bagian 5 dan 23 soal bagaimana halaman seperti ini bisa ditemukan: halaman yang memuat key kecil / key lemah yang sudah terkenal).
- **Puzzle Solver.** Antarmuka memilih nomor puzzle, menampilkan rentang key dan address target puzzle.
- **Brainwallet Finder.** Dia mengetik contoh passphrase sederhana (di video terlihat contoh sekelas `password1`) dan tool menurunkan address-nya dan mengecek saldo.
- **Vanity Search.** Generate terus sampai address cocok dengan pola awalan yang diminta.
- **BTC 500 Finder.** Klaim memulihkan address berisi 500 BTC dari WIF yang tidak lengkap (dibedah di Bagian 15 — secara komputasi tidak masuk akal pada kecepatan yang ditampilkan).
- **Solo Mining.** Panel mining dengan hashrate tampil 0 H/s dan daftar “pemenang mining realtime” — ini feed publik, bukan hasil mining browser itu sendiri.
- **Balance Finder metode hexadecimal.** Memindai rentang hex berurutan / acak.
- **Seed Phrase Lottery / Mnemonic Checker.** Menghasilkan frasa BIP39 acak dan mengecek saldonya; juga memeriksa validitas checksum frasa yang dimasukkan.
- **Burn Address Maker.** Menghasilkan alamat bakar terkenal, contoh yang terlihat sekelas `1BitcoinEaterAddressDontSendf59kuE`.
- **Solana / Ethereum Seed Recovery.** Form untuk frasa dengan kata hilang bertanda `?`.
- **BTC Tools (menu turunan).** RSZ Generator (ekstrak R, S, Z dari transaksi), R/S/Z/K Calculator, Pubkey X/Y, Pubkey→Address, Private→Address, Private Key Converter (hex↔WIF).
- **Nonce Reuse Calculator.** Memasukkan dua signature yang R-nya sama dan menghitung private key (matematikanya nyata — Bagian 12).
- **Vulnerability Scanner (`Bitcoin Transaction Security Analyzer`).** Memasukkan satu address, mencentang Nonce Reuse / High-S Malleability / Short Nonce (Lattice) / Polynonce (Linear), menekan “RUN VULNERABILITY AUDIT”. Contoh hasil di screenshot: 50 Tx, Nonce Reuse Status: CRITICAL, High-S: 47 Tx, Lattice Candidates: 0, Polynonce Alert: POSSIBLE LEAK, dan log yang berteriak “VULNERABILITY! Nonce Reuse detected” dengan nilai R yang sama antar transaksi. Bedah kritisnya di Bagian 16: deteksi R sama itu nyata dan bisa dicek siapa pun dari data publik; label CRITICAL untuk High-S dan “polynonce possible leak” jauh lebih lemah buktinya.
- **Randstorm Wallet Scanner.** Form: Start Timestamp (Epoch Sec) `1293753600`, End Timestamp `1451606399`, Keys Per Request 10, Delay 1.0 detik, Mode Random Timestamp. Log menampilkan, per timestamp: private key hex hasil replay PRNG era itu, lalu address P2PKH compressed, P2PKH uncompressed, P2SH-P2WPKH, dan Bech32 — semuanya 0.00000 BTC pada contoh yang terlihat. Rentang timestamp itu persis 31 Des 2010 – 31 Des 2015, jendela Randstorm.
- **Screenshot terpisah — Jackpot Found.** Pop-up: “Found 0.02027864 BTC on address: `3NF7VcQwLUCQuktZfPb2k5w488bHSuk2c8`”, lengkap dengan Private Key (WIF Uncompressed) dan Private Key (WIF Compressed) yang ditampilkan terang-terangan. Address P2SH seperti ini yang isinya berasal dari key lemah terkenal adalah pola klasik “alamat umpan / alamat lemah yang masih menerima kiriman” (Bagian 22).

## Bagian 3 — Membaca thread komentar: klaim vs realita

Thread pada postingan “bitcoin gratis” (caption Ahmad: “Di saat market sedang crash, malah makin rame yang buang kesini lol”):

- **Sidori Wahyu:** “Cair dah IDR 8 juta lebih ini.”
  - Ahmad menjawab: “total dalam laman itu 0.2 BTC om, yg nampil itu satu wallet aja”.
  - Penilaian: yang ditampilkan adalah *satu halaman directory* yang total saldo address-address di dalamnya ±0,2 BTC. Halaman seperti ini ada karena key-key di rentang kecil (misalnya private key bernilai sangat kecil) memang dipakai orang iseng di masa lalu dan masih menerima dust. Itu bukan halaman acak.
- **Kia Black:** “Programnya nyari private key secara acak apa emang punya database wallet lama yg udah ditinggal pemiliknya?”
  - Ahmad: “full database gak perduli mau dormant atau new, semua BTC ada disitu”.
  - Penilaian: salah secara harfiah, benar secara trik bahasa. Semua key “ada” di directory dalam arti semua *angka* ada di garis bilangan dan bisa dihitung halamannya. Tidak ada penyimpanan, dan tidak ada kemampuan praktis mencapai halaman wallet normal (Bagian 5–6).
- **Muhammad Naufal Al Fattah:** “bisa dibelanjakan itu?” — Ahmad: “bisa kecuali burn address”.
  - Penilaian: secara teknis benar: siapa pun yang memegang private key bisa menandatangani transaksi. Secara hukum: membelanjakan isi wallet orang lain tanpa izin adalah pencurian (Bagian 24). Pengecualian burn address benar karena alamat bakar memang dirancang tidak diketahui private key-nya.
- **Kia Black:** “blockchain cuma nyimpen transaksi ama info saldo ya bukan private key. private keynya dapet dari mana?” — Ahmad: “dari kurva secp256k1”.
  - Penilaian: setengah benar. Address memang diturunkan dari kurva. Tetapi kurva tidak “memberikan” private key orang; kurva hanya memungkinkan menghitung maju dari kandidat key yang *kamu pilih sendiri*. Seluruh permainan ada pada bagaimana kandidat itu dipilih.
- **Kia Black:** “berarti programnya generate angka private key trus diturunin jadi public key trus dicocokin ama address yg ada saldonya? klo gitu gimana cara program nentuin rentang angka yg harus dicari? kemungkinan kombinasinya gede banget”
  - Ini pertanyaan paling tajam di thread, dan Ahmad menghindar: “Itu kita gak bisa kasi tahu disini om. Clue nya gampang kok, selama kita tahu entropy apa yg digunakan untuk membuat sebuah wallet, ya kita bisa menebak kemungkinan yg ada. Sampel paling sederhana kayak kasus hardware wallet Coldcard yg bocor baru-baru ini, itu cuma lompatan tiap 1 juta aja om”
  - Penilaian: jawaban terakhir itu justru pengakuan tidak langsung bahwa metodenya adalah *menyerang entropy*, bukan menyerang Bitcoin. “Rentang rahasia” = daftar kelas wallet lemah yang entropinya diketahui publik dari riset keamanan. Klaim spesifik soal Coldcard dengan “lompatan tiap 1 juta” tidak terverifikasi dalam riset ini (Bagian 30) dan harus diperlakukan sebagai klaim lisan penjual sampai ada disclosure primer.
- **Kia Black:** “hexadecimal itu cuma representasi nilai private keynya kan? bisa dibikin berurutan/random. tapi yg bikin menarik justru sumber randomnya itu sendiri. klo sumber entropynya lemah, kemungkinan nilai yg dihasilkan juga bisa lebih terbatas, bener begitu?”
  - Penilaian: Kia benar sepenuhnya, dan ini inti seluruh dokumen. Hex tidak menyusutkan apa pun. Sumber randomness-lah yang menyusutkan ruang pencarian dari 2^256 menjadi, misalnya, 2^32.

## Bagian 4 — Fondasi teknis

### 4.1 Private key hanyalah sebuah angka

- Private key Bitcoin adalah bilangan bulat `k` dengan `1 ≤ k < n`, di mana `n` adalah orde kurva secp256k1:
  - `n = 115792089237316195423570985008687907852837564279074904382605163141518161494336`
  - Nilai ini sedikit di bawah 2^256.
- Ditulis dalam hex, key adalah 64 karakter. Ditulis dalam desimal, 78 digit. Ditulis dalam biner, 256 bit. Ketiganya angka yang sama.
- Tidak ada pendaftaran, tidak ada server penerbit. Wallet “dibuat” hanya dengan memilih angka ini. Keamanan seluruh sistem bertumpu pada: angka itu dipilih secara acak seragam dari ruang yang sangat besar dan tidak pernah bocor.

### 4.2 Dari private key menjadi address (arah maju, mudah)

- Public key: `P = k · G`, perkalian titik generator kurva secp256k1. Hasilnya titik dengan koordinat (X, Y).
- Bentuk compressed: awalan `02`/`03` + koordinat X (33 byte). Bentuk uncompressed: awalan `04` + X + Y (65 byte). Satu private key menghasilkan kedua bentuk ini, dan keduanya sah.
- Address Legacy (P2PKH): `Base58Check(0x00 || RIPEMD160(SHA256(public key)))`, berawalan `1`.
- Address Nested SegWit (P2SH-P2WPKH): hash dari script SegWit dibungkus P2SH, berawalan `3`.
- Address Native SegWit (P2WPKH, Bech32): encoding Bech32 dari program witness, berawalan `bc1q`.
- Address Taproot (P2TR, Bech32m): berawalan `bc1p`, memakai skema Schnorr (BIP340) dan tweaking — tidak memakai ECDSA dan tidak punya masalah nonce dengan pola yang sama persis, meskipun implementasi nonce Schnorr tetap harus hati-hati.
- Karena arah maju ini murah, siapa pun bisa membuat “directory” : pilih angka, hitung address-nya. Inilah seluruh trik situs directory.

### 4.3 Arah mundur (yang mustahil)

- Dari public key kembali ke private key disebut masalah logaritma diskret kurva eliptik (ECDLP). Untuk key acak penuh, tidak ada algoritma klasik yang layak.
- Dari address kembali ke public key bahkan lebih jauh: address adalah hash satu arah dari public key; public key baru terungkap ke publik ketika pemiliknya membelanjakan dana (public key muncul di script transaksi).
- Pengecualian penting untuk riset: bila public key *sudah* terungkap dan key diketahui berada di rentang kecil, algoritma seperti Pollard’s Kangaroo menyelesaikan ECDLP dalam waktu sekitar akar kuadrat lebar rentang (Bagian 8).

### 4.4 WIF, hex, dan format lain

- WIF (Wallet Import Format) adalah Base58Check dari: byte versi `0x80` + private key 32 byte + (opsional) byte `0x01` penanda compressed + checksum 4 byte.
  - WIF uncompressed umumnya berawalan `5`.
  - WIF compressed umumnya berawalan `K` atau `L`.
- Konversi hex ↔ WIF ↔ “mini private key” dan sebagainya adalah kalkulator encoding. Tool converter RDK03 tidak mengandung rahasia apa pun.
- Checksum WIF penting untuk recovery: 4 byte checksum membuang sebagian besar kandidat salah saat brute force karakter hilang, sehingga pencarian bisa diverifikasi tanpa memanggil jaringan.

### 4.5 Empat format address dari satu key

- Klaim “realtime balance (4 jenis address)” berarti: untuk tiap kandidat key, dia menurunkan P2PKH compressed, P2PKH uncompressed, P2SH-P2WPKH, dan P2WPKH (Bech32), lalu mengecek saldo keempatnya.
- Itu sebabnya tool passphrase desktop-nya menulis “75 aka 300 address / request”: 75 kandidat × 4 address.
- Ini praktik standar semua scanner, bukan keunggulan khusus.


---

## Bagian 5 — Mitos “database semua private key”

### 5.1 Bagaimana situs directory sebenarnya bekerja

- Situs directory tidak menyimpan key. Mereka menghitung halaman saat diminta.
- Rumus halaman pada keys.lol (diteliti dan didokumentasikan publik): tiap halaman berisi 128 key, dan key pertama halaman `p` adalah `(p − 1) × 128`. Halaman 10 misalnya dimulai dari seed/key 1152 dan berakhir 1279.
- Versi RDK03 terlihat memakai gagasan yang sama dengan ukuran halaman dan pengalamatan halamannya sendiri: nomor halaman raksasa yang terlihat di screenshot (misalnya halaman `1523580121543634150310144539587998787537336372093090847139541620283133703873`) tidak lain adalah pengkodean posisi di ruang key.
- “Go to Page”, “Random Page”, “Lucky Draw”, “Auto Start”, “Custom Range Page Scan”, “Start Page / End Page” — semua itu hanya navigasi di garis bilangan.

### 5.2 Kenapa penyimpanan harfiah mustahil

- Jumlah key valid ≈ 1,16 × 10^77.
- Menyimpan 1 byte saja per key membutuhkan ±10^77 byte — sebanding dengan jumlah atom di alam semesta teramati (diperkirakan 10^78–10^82, tetapi itu atom, bukan byte penyimpanan yang bisa dialamatkan).
- Kesimpulan yang didokumentasikan analis directory: situs seperti ini adalah “kalkulator saku” yang menghitung halaman yang kamu minta; menghitung halaman mudah, *memilih* halaman yang berisi wallet target itulah yang mustahil.

### 5.3 Kenapa halaman tertentu bisa berisi total 0,2 BTC

- Key bernilai sangat kecil (1, 2, 3, …) adalah key pertama yang dicoba semua orang sejak 2009. Address-address itu terkenal, terdokumentasi, dan selama bertahun-tahun menerima kiriman iseng / dust / “pembakaran” kecil.
- Contoh klasik: private key `1` menghasilkan address uncompressed `1EHNa6Q4Jz2uvNExL497mE43ikXhwF6kZm` yang riwayat transaksinya sangat ramai.
- Jadi satu halaman di rentang awal bisa menjumlah saldo belasan address bersejarah. Menampilkan halaman itu dan berkata “total dalam laman itu 0,2 BTC” adalah benar dan sekaligus menyesatkan: halaman itu dicapai karena orang tahu persis di mana mencarinya.

### 5.4 Large Bitcoin Collider (LBC) — versi serius dari ide yang sama

- LBC (lbc.cryptoguru.org) adalah upaya terdistribusi komunitas yang, meniru Large Hadron Collider, menghabiskan tahun-tahun memindai rentang key berurutan dan memeriksa tabrakan dengan daftar address bersaldo.
- Setelah memindai triliunan key, temuan LBC didominasi address-address puzzle dan key lemah yang memang sudah dicurigai — bukan wallet acak normal. LBC adalah bukti empiris skala besar bahwa scanning membabi buta hampir tidak menghasilkan apa-apa selain target yang entropinya memang runtuh.

## Bagian 6 — Matematika kemustahilan brute force acak

Angka-angka ini yang harus selalu dipegang setiap kali melihat klaim hunter mana pun:

- Ruang key penuh: 2^256 ≈ 1,16 × 10^77 kandidat.
- Ruang address (hash160): 2^160 ≈ 1,46 × 10^48 kemungkinan.
- Jumlah address yang pernah bersaldo: orde puluhan juta (sekitar 58 juta address non-nol pada data 2026 yang dikutip analis keys.lol).
- Peluang satu tebakan acak seragam mengenai address bersaldo: sekitar 58.000.000 / 2^160 ≈ 3,97 × 10^-41.
- Pada kecepatan tool di video (±2.000 key/detik):
  - memeriksa 2^256 key butuh ±10^66 tahun.
- Pada kecepatan pool puzzle kolaboratif tercepat yang terpublikasi (±150 miliar key/detik untuk rentang puzzle):
  - itu pun hanya relevan karena rentang puzzle sudah dipersempit oleh penciptanya; untuk ruang penuh tetap tidak berarti.
- Perbandingan energi/informasi yang sering dipakai peneliti: menghitung sampai 2^256 saja (tanpa melakukan apa pun per angka) sudah melampaui batas termodinamika yang masuk akal untuk komputasi klasik di Bumi.
- Kesimpulan praktis: **setiap temuan nyata dalam sejarah selalu berasal dari penyempitan ruang**, bukan dari keberuntungan acak:
  - ruang disempitkan oleh pencipta (Puzzle),
  - oleh kebodohan passphrase manusia (brainwallet),
  - oleh bug PRNG (Randstorm, Milk Sad, Android SecureRandom 2013, Profanity 2022),
  - oleh kebocoran tanda tangan (nonce reuse / bias),
  - atau oleh pemiliknya sendiri yang memberi petunjuk recovery.

## Bagian 7 — Bedah topik: Randstorm

### 7.1 Ringkasan satu paragraf

Randstorm adalah nama yang diberikan firma recovery Unciphered pada November 2023 untuk sekumpulan bug yang membuat wallet browser berbasis BitcoinJS yang dibuat sekitar 2011–2015 menghasilkan private key yang jauh lebih bisa ditebak dari yang seharusnya. Akarnya: BitcoinJS memakai fungsi `SecureRandom()` dari library JSBN, yang pada browser era itu mengisi pool entropinya dari `Math.random()` browser — yang di Chrome/V8 saat itu adalah generator MWC1616 yang lemah — dan mencampurnya dengan cara yang kehilangan sebagian besar entropi. Wallet yang sudah terlanjur dibuat dengan key lemah itu tetap lemah selamanya sampai dananya dipindahkan.

### 7.2 Kronologi

- 2011–2015: wallet web populer (terutama Blockchain.info yang kini Blockchain.com, dan situs-situs berbasis BitcoinJS / bitaddress.org era itu) menghasilkan key di browser memakai tumpukan JavaScript tersebut.
- Maret 2014: BitcoinJS menghentikan pemakaian JSBN. Perbaikan library tidak memperbaiki key yang sudah dibuat.
- 2015: kelemahan `Math.random()` browser generasi itu mulai dibahas peneliti.
- 2018: peneliti dengan nama samaran “ketamine” melaporkan beberapa kelemahan `SecureRandom()` BitcoinJS/JSBN secara publik.
- Januari 2022: Unciphered, saat gagal memulihkan wallet Blockchain.info 2014 milik klien yang sah, menemukan kembali rantai bug ini.
- Selama ±22 bulan: Unciphered melakukan coordinated disclosure ke Blockchain.com, BitGo, BitPay, Blockstream, Dogechain.info / Block.io, Bitaddress.org, Coinkite, dan proyek-proyek terkait; membuktikan eksploitasi pada beberapa wallet pra-Maret-2012.
- 14 November 2023: disclosure publik Randstorm. Tidak ada CVE (ini kumpulan bug lintas library dan browser, bukan satu produk berversi tunggal).
- Situs pemeriksaan yang disediakan untuk pemilik wallet: Keybleed (keybleed.com) — ditujukan agar pemilik memeriksa wallet lamanya sendiri dan memindahkan dana.

### 7.3 Mekanisme teknis, langkah demi langkah

- Lapisan 1 — kebutuhan: generator key membutuhkan byte acak kriptografis. Di browser modern sumbernya Web Crypto `crypto.getRandomValues()`. Di browser awal 2010-an, API itu belum tersedia / belum dipakai jalur kode yang diambil library.
- Lapisan 2 — JSBN `SecureRandom()`: library bilangan besar JSBN menyediakan generator “aman” yang memelihara pool byte, mengisinya dari sumber yang tersedia, lalu mengaduknya memakai cipher RC4/Arcfour untuk menghasilkan byte keluaran.
- Lapisan 3 — sumber isian pool: pada kondisi browser saat itu, isian pool banyak bergantung pada `Math.random()`.
- Lapisan 4 — `Math.random()` V8 era itu (MWC1616): generator multiply-with-carry yang state internal efektifnya kecil (dua state 16-bit, seed efektif sekitar 32-bit) dan tidak dirancang untuk kriptografi. Urutan keluarannya bisa direkonstruksi / diprediksi jauh lebih mudah dari yang diasumsikan.
- Lapisan 5 — kehilangan tambahan: cara pool diisi sebagian, diaduk, dan dipakai memangkas entropi efektif lebih jauh. Beberapa analisis sekunder menyebut entropi efektif bisa turun hingga sekitar 48 bit untuk keluaran tertentu; angka pastinya bergantung browser, versi, waktu pembuatan, dan apakah ada sumber entropi tambahan (gerakan mouse / ketikan pada generator seperti bitaddress versi tertentu). Angka 48-bit ini harus dibaca sebagai “orde puluhan bit, bukan 256 bit”, bukan konstanta universal.
- Hasil akhir: private key yang *terlihat* seperti angka 256-bit acak sebenarnya dipilih dari himpunan kandidat yang jauh lebih kecil dan terstruktur menurut waktu pembuatan.

### 7.4 Kenapa scanner RDK03 memakai timestamp

- Form Randstorm Scanner dia persis mencerminkan model serangan risetnya:
  - Start Timestamp `1293753600` = 31 Des 2010 00:00:00 UTC (dibulatkan di UI-nya sebagai awal jendela).
  - End Timestamp `1451606399` = 31 Des 2015 23:59:59 UTC.
  - Per timestamp yang dicoba, tool me-replay pipeline PRNG era itu untuk menurunkan kandidat private key, lalu menurunkan 4 format address dan mengecek saldo.
  - “Mode Random Timestamp” = melompat antar detik di jendela itu ketimbang berurutan.
- Ini meniru pendekatan yang masuk akal untuk kelas kerentanan ini, karena banyak implementasi menanam waktu (dan state PRNG yang berkaitan dengan sesi browser) ke dalam proses pembuatan key. Tetapi implementasi yang benar-benar cocok per situs / per versi browser sangat detail; scanner generik satu ukuran untuk semua situs akan menghasilkan sangat banyak negatif palsu dan melewatkan variasi penting.
- Tingkat kesulitan menurut Unciphered sendiri tidak rata:
  - wallet pra-Maret 2012: paling mudah diserang,
  - wallet 2013–2015: makin sulit karena sebagian jalur mendapat entropi tambahan,
  - hanya sekitar 3–5% dari wallet yang “berpotensi terdampak” yang dinilai benar-benar bisa diserang praktis, dari total perkiraan ±1,4 juta BTC yang berada di wallet yang berpotensi terdampak (angka perkiraan Unciphered pada kurs ±36.500 USD/BTC saat disclosure, setara perkiraan nilai berisiko 1,5–2,5 miliar USD).

### 7.5 Apa yang dilakukan peneliti sah vs yang dilakukan hunter

- Peneliti sah (Unciphered): menemukan lewat kasus klien sendiri, menahan publikasi ±22 bulan, memberi tahu penyedia wallet, menyediakan alat cek untuk pemilik, menolak menerbitkan proof-of-concept penuh karena akan langsung membahayakan puluhan ribu wallet.
- Hunter: mengambil jendela waktu dan gagasan replay yang sama, membungkusnya sebagai scanner saldo, dan membiarkan pengguna memutuskan address siapa yang akan diperiksa.
- Perbedaan keduanya bukan pada matematikanya, melainkan pada izin, tujuan, dan penanganan hasilnya.

### 7.6 Mitigasi untuk pemilik wallet lama (bagian yang benar-benar berguna)

- Jika kamu (atau siapa pun yang membaca dokumen ini) masih memegang wallet yang dibuat di situs web pada 2011–2015, anggap key-nya berpotensi lemah tanpa perlu membuktikan sebaliknya.
- Buat wallet baru dengan perangkat lunak modern yang terawat / hardware wallet, dari seed yang dihasilkan perangkat itu sendiri.
- Pindahkan dana ke address wallet baru. Membuka backup lama di aplikasi baru **tidak** memperbaiki key lama; yang menyelamatkan dana adalah memindahkannya ke key baru.
- Jangan memasukkan seed / private key lama ke situs “checker” acak yang meminta rahasia. Checker yang sah hanya membutuhkan address publik.

## Bagian 8 — Bedah topik: Bitcoin Puzzle (1000 BTC Challenge)

### 8.1 Apa itu

- Pada 15 Januari 2015, 18:07 UTC, blok 339.085, satu transaksi membagikan dana ke 256 address. Address ke-`n` menerima `n × 0,001` BTC dan private key-nya sengaja dipilih di rentang `[2^(n−1), 2^n)`.
- Total awal: 32,896 BTC.
- Penciptanya anonim; di forum Bitcointalk ia kemudian muncul dengan nama `saatoshi_rising`. Thread penemuan/utamanya dibuka pengguna Bulista pada 28 Des 2015 setelah menemukannya “bermain dengan bot”-nya, dan thread itu masih aktif bertahun-tahun kemudian (ribuan balasan).
- Tujuan yang dinyatakan pencipta: demonstrasi seberapa besar ruang key Bitcoin, dengan hadiah yang membesar seiring bit.

### 8.2 Perubahan hadiah dan status

- 2017: dana address #161–#256 yang tidak terjangkau dipindahkan untuk menaikkan hadiah address yang lebih rendah; himpunan puzzle yang aktif menjadi 160 address.
- 2019: pencipta mengirim 1.000 satoshi dari address-address kelipatan 5 tertentu (#65, #70, …, #160). Transaksi belanja ini **mengungkap public key** address-address tersebut ke publik — fakta yang mengubah strategi serangan untuk nomor-nomor itu (lihat 8.3).
- 16 April 2023: hadiah address yang belum terpecahkan dinaikkan ±10 kali lipat lagi. Total hadiah keseluruhan seri yang dilacak tracker publik: 988,498 BTC (gabungan yang sudah dan belum diambil).
- Status yang konsisten antar tracker publik pada akhir 2026: sekitar 903 BTC masih belum diambil, tersebar di 77 address yang belum terpecahkan (dari 160).
- Nomor yang sudah terpecahkan mencakup #1–#69 (dengan #66, #67, #68, #69 terpecahkan berurutan pada 2024–2025) dan setiap kelipatan 5 sampai #135.

### 8.3 Dua rezim pencarian yang berbeda

- **Tanpa public key (mis. #71, #72, #73): brute force address.**
  - Satu-satunya jalan: untuk tiap kandidat key di rentang, hitung address, bandingkan dengan target.
  - Lebar rentang #71 adalah 2^70 ≈ 1,18 × 10^21 key.
  - Pool kolaboratif btcpuzzle.info melaporkan kecepatan orde 150 miliar key/detik dan membagi rentang #71 menjadi 33.554.432 potong rentang, masing-masing ±35 triliun key; pada akhir Nov 2026 baru sekitar 1% rentang yang terpindai, dan proyeksi pool itu sendiri untuk menghabiskan seluruh rentang adalah orde ratusan tahun (perkiraan yang dikutip pers: ±320 tahun pada laju saat itu).
- **Dengan public key terungkap (kelipatan 5: #75, #80, …, dan yang sudah dibelanjakan): Pollard’s Kangaroo.**
  - Karena public key diketahui, masalahnya menjadi ECDLP di interval yang diketahui.
  - Algoritma Kangaroo (Pollard’s lambda) menyelesaikannya dalam operasi sekitar `±2 × √lebar_rentang`, bukan selebar rentang penuh.
  - Itulah kenapa #120–#135 bisa terpecahkan padahal rentang mentahnya jauh lebih besar dari #71: mereka menyerang public key dengan Kangaroo, bukan address dengan brute force.
  - Implementasi yang dikenal publik: `Kangaroo` oleh Jean-Luc Pons, dan `RCKangaroo` oleh RetiredCoder (yang kemudian tercatat memecahkan #135 pada 2026 menurut liputan tracker).

### 8.4 Drama mempool: menemukan saja tidak cukup

- Saat solver membelanjakan hadiah puzzle, transaksi yang ia siarkan ke mempool publik **mengungkap private key secara tidak langsung** (tanda tangan + public key memungkinkan siapa pun yang memantau dan cukup cepat untuk menghitung / menyalin dan mengganti transaksi dengan fee lebih tinggi ke address miliknya).
- Kasus terdokumentasi:
  - Puzzle #66 (12 Sep 2024, hadiah 6,6 BTC): transaksi penemu diganti di mempool; sebagian besar hadiah berakhir ke pihak lain, penemu awal hanya mempertahankan sebagian kecil (±0,66 BTC menurut kronik tracker).
  - Puzzle #67 dan #68 (Feb–Apr 2025): solver belajar dari kasus #66 dan mengirim transaksi langsung ke penambang / pool penambang tanpa menyiarkannya ke mempool publik terlebih dahulu.
  - Puzzle #69 (Apr 2025): kembali ada perebutan; kronik tracker mencatat hadiah akhirnya berpindah lewat beberapa transaksi pengganti.
- Pelajaran risetnya: di ekosistem ini ada bot yang memantau mempool 24 jam khusus untuk membajak klaim puzzle dan sweeping address lemah. Ini bukan teori (lihat juga Bagian 22).

### 8.5 Ekosistem dan situs puzzle (direktori rinci ada di Bagian 18–21)

- Tracker: privatekeys.pw (halaman puzzle-nya mencatat status, hadiah, rentang hex, dan transaksi pengambilan tiap nomor), btcpuzzle.info (pool + tracker), writteninbitcoin.com (kronik puzzle), cryptographyserver.online (mirror kronik “~1000 BTC Challenge”).
- Pool: btcpuzzle.info menjalankan dua model:
  - *Solo pool* untuk #71 (dan antrean #72, #73): server membagi rentang agar tidak ada pekerjaan ganda; yang menemukan key menyimpan seluruh hadiah dan server tidak mempelajari key-nya.
  - *Shared pool* untuk #140 (Kangaroo): hadiah dibagi proporsional menurut kontribusi kerja, dengan bonus penemu dan fee pool (ketentuan yang tampil di situs: 95% untuk kontributor termasuk bonus penemu 2,5%+2,5%, 5% fee pool).
  - Pool menyediakan “test pool” Puzzle #38 agar pendatang baru bisa mengalami seluruh alur dan menemukan key dalam hitungan menit — cara belajar yang sah dan memang disediakan.
- Forum: thread Bitcointalk `topic=1306983` adalah arsip utama diskusi sejak 2015; thread pool solo #66/#67/#68 di `topic=5454194`.
- Perangkat lunak: BitCrack (brichard19), VanitySearch (Jean-Luc Pons), KeyHunt (albertobsd), Kangaroo (Jean-Luc Pons), RCKangaroo (RetiredCoder), bitcrackrandomiser (ilkerccom, klien pool).

### 8.6 Penilaian klaim RDK03 soal puzzle

- Menu “Online Bitcoin Puzzle Solver” di browser, pada kecepatan ribuan key/detik, tidak punya peluang terukur pada nomor yang belum terpecahkan (#71 membutuhkan ±10^21 pemeriksaan).
- Nilai satu-satunya menu itu adalah edukasi antarmuka: memilih nomor, melihat rentang dan address target.
- Solver puzzle yang serius adalah program GPU native (CUDA) yang berjalan berminggu-minggu sampai bertahun-tahun, sering dalam pool, dengan manajemen checkpoint dan strategi klaim anti-bajak. Tidak ada yang seperti itu yang bisa berjalan sebagai halaman Blogspot.


---

## Bagian 9 — Bedah topik: Brainwallet dan passphrase finder

### 9.1 Definisi

- Brainwallet klasik: private key = `SHA256(passphrase)` — satu putaran hash dari frasa yang dihafal manusia. Tidak ada salt, tidak ada peregangan kunci (key stretching), tidak ada RNG.
- Varian lain memakai SHA256 berulang, atau frasa yang di-hash lalu dipakai sebagai seed BIP32, tetapi kelemahan intinya sama: seluruh keamanan = tebakan-ability frasa manusia.

### 9.2 Kenapa ini runtuh total

- Manusia memilih dari himpunan yang sangat kecil dan sangat tidak rata: kata kamus, nama, tanggal, lirik lagu terkenal, kutipan buku/film, slogan, password yang sudah bocor dari peretasan situs lain.
- SHA256 dirancang cepat. GPU modern menghitung miliaran hash per detik, dan bahkan tool riset tahun 2015 sudah mendemonstrasikan skala besar:
  - Ryan Castellucci mempresentasikan **Brainflayer** di DEF CON 23 (Agustus 2015) — cracker brainwallet proof-of-concept open source.
  - Makalah pendamping (“The Bitcoin Brain Drain”, Vasek dkk.) memeriksa ratusan miliar kandidat dan menemukan ratusan brainwallet yang pernah berisi dana; studi-studi sesudahnya menyimpulkan hampir semua brainwallet yang teridentifikasi (±98%) telah dikuras penyerang.
- Karena derivasinya deterministik dan blockchain bersifat publik, penyerang bekerja sepenuhnya offline: susun daftar address brainwallet yang pernah menerima dana, lalu uji kamus raksasa terhadap daftar itu. Tidak perlu menyentuh server korban.

### 9.3 Tool desktop RDK03 dalam konteks ini

- Yang ditampilkan screenshot-nya — wordlist 2.415.847 baris dipindai per batch, 439 ribu sudah dicoba, 0 ditemukan — adalah persis alur Brainflayer/BTCRecover versi GUI dengan pengecekan saldo online.
- Perbedaannya dengan riset 2015: Brainflayer memakai bloom filter dari daftar address target agar pengujian berjalan offline dengan kecepatan penuh; pengecekan saldo lewat API per batch (75 kandidat / request, delay 1 detik) jauh lebih lambat dan mudah dibatasi (rate limit) oleh penyedia API.
- Frasa “hiper” pada nama file wordlist-nya menunjukkan wordlist gabungan besar (kemungkinan gabungan kamus, daftar password bocor, dan daftar frasa) — praktik standar password cracking, sama seperti wordlist `rockyou.txt` di dunia cracking hash.

### 9.4 Contoh frasa yang secara historis selalu kalah

- Satu kata kamus apa pun.
- Lirik lagu terkenal, ayat terkenal, kutipan terkenal — semuanya sudah ada di wordlist penyerang, dalam banyak bahasa (di directory RDK03 sendiri terlihat contoh passphrase bahasa Jepang berupa lirik/frasa puitis yang dimasukkan ke Brain Wallet Passphrase Search).
- Frasa yang “kelihatan acak” tetapi berasal dari karya terbitan mana pun.
- Password yang pernah dipakai di layanan lain dan bocor.

### 9.5 Status brainwallet hari ini

- Komunitas keamanan menganggap brainwallet klasik **mati dan tidak boleh dipakai**. Wallet modern memakai entropy kriptografis 128–256 bit yang di-encode menjadi mnemonic BIP39 — frasa 12/24 kata itu *bukan* brainwallet, karena kata-katanya dipilih mesin dari entropy yang kuat, bukan dipilih manusia.

## Bagian 10 — Bedah topik: Milk Sad, Trust Wallet, dan keruntuhan entropy 32-bit lainnya

Pola yang sama berulang dalam sejarah. Empat kasus terdokumentasi yang wajib dikenal sebelum menilai klaim hunter mana pun:

### 10.1 Milk Sad — Libbitcoin Explorer `bx seed` (CVE-2023-39910)

- Libbitcoin Explorer (`bx`) versi 3.0.0–3.6.0 menyediakan perintah `bx seed` untuk menghasilkan entropy.
- Implementasinya memakai PRNG Mersenne Twister (mt19937) yang di-seed dari waktu sistem 32-bit. Akibatnya, berapa pun panjang keluaran yang diminta, entropy sebenarnya maksimal 2^32 ≈ 4.294.967.296 kemungkinan.
- Tim penemu (yang menamai kasus ini dari mnemonic yang selalu dihasilkan seed waktu 0: “milk sad wage cup reward umbrella raven visa give list decorate bulb …”) menemukannya saat menyelidiki pencurian misterius.
- Eksploitasi di dunia nyata tercatat sekitar Juni–Juli 2023; perkiraan kerugian yang dilaporkan riset Zellic/peneliti sekitar 900 ribu USD dari ribuan wallet terdampak, lintas beberapa blockchain.
- Tanggapan vendor yang tercatat di CVE: vendor berpendapat dokumentasi sudah memperingatkan `bx seed` tidak untuk keamanan kriptografis; perintah itu kemudian dihapus/diperbaiki. Bagi korban, perbedaan pendapat itu tidak mengembalikan dana: pelajarannya adalah jangan pernah memakai keluaran tool pengembang sebagai entropy wallet bernilai.
- Relevansi ke postingan Ahmad: dia sendiri menyebut “kasus drain di milksad” sebagai contoh sumber entropy yang bisa ditebak. Di titik ini dia benar — kasusnya nyata dan terdokumentasi sebagai CVE-2023-39910.

### 10.2 Trust Wallet browser extension (2022–2023, CVE-2023-31290)

- Ledger Donjon menganalisis generator entropy versi awal ekstensi browser Trust Wallet yang memakai implementasi WebAssembly dari Mersenne Twister dengan seed 32-bit.
- Wallet yang dibuat oleh versi terdampak pada jendela waktu itu bisa direkonstruksi hanya dari address publiknya dengan menguji ±2^32 seed.
- Vendor menerbitkan advisory dan pengguna terdampak diminta memindahkan dana.

### 10.3 Android SecureRandom (Agustus 2013)

- Bug pada SecureRandom Android menyebabkan nonce ECDSA (nilai `k`) bertabrakan antar tanda tangan pada aplikasi wallet Android era itu.
- Hasilnya adalah gelombang pencurian lewat nonce reuse (Bagian 12) dan perbaikan darurat di seluruh ekosistem. Ini bukti tertua bahwa kegagalan RNG — bukan kegagalan kurva — adalah pembunuh wallet yang sebenarnya.

### 10.4 Profanity — generator vanity Ethereum (2022)

- Tool vanity address “Profanity” populer untuk membuat address Ethereum berpola cantik.
- Peneliti menemukan ia menanam seed 32-bit lalu memperluasnya secara deterministik; seluruh ruang key yang bisa dihasilkan tool itu hanya ±2^32 dan bisa dipindai GPU dalam waktu singkat.
- Kerugian paling terkenal yang dikaitkan: eksploitasi Wintermute (September 2022, sekitar 160 juta USD) yang address-nya dibuat dengan Profanity.
- Pelajaran yang relevan ke fitur “Vanity Search” RDK03: vanity generator yang salah adalah pabrik wallet lemah; vanity generator yang benar (entropy penuh, hanya *memfilter* hasil) aman tetapi lambat sebanding panjang pola.

### 10.5 Benang merah keempat kasus

- Tidak satu pun memecahkan kurva / hash.
- Semuanya adalah **bottleneck entropy di titik pembuatan**: 256-bit di kertas, 32-bit (atau puluhan bit) pada kenyataannya.
- Scanner yang “berburu” kelas ini pada dasarnya memutar ulang (replay) generator rusak tersebut pada seluruh ruang seed-nya yang kecil dan mencocokkan address. Itu sebabnya timestamp / seed menjadi parameter utama scanner semacam Randstorm scanner RDK03.

## Bagian 11 — Bedah topik: Master seed deterministik non-mnemonic buatan dev

- Postingan Ahmad yang mengiringi tool Deterministic Wallet Generator-nya berargumen: sebagian developer sengaja tidak memakai mnemonic; mereka memilih / memasukkan master seed hex sendiri dan menurunkan wallet lewat jalur BIP32 “tersembunyi”, berharap brute force seed phrase tidak akan menemukannya.
- Penilaian teknis:
  - BIP32 memang memungkinkan master seed berupa byte mentah apa pun (itulah yang di-encode BIP39 menjadi kata-kata; mnemonic hanyalah encoding yang ramah manusia + checksum).
  - Jalur derivasi non-standar (misalnya path khusus selain BIP44 `m/44'/0'/0'`, BIP49 `m/49'/0'/0'`, BIP84 `m/84'/0'/0'`) memang tidak akan ditemukan oleh scanner yang hanya memeriksa path standar. Ini “keamanan lewat ketidakpopuleran” yang rapuh, bukan kriptografi tambahan.
  - Seluruh keamanan tetap bertumpu pada entropy master seed-nya. Seed contoh di screenshot dia sendiri — pengulangan blok `1111`, `aaaaaa`, `22222222`, `bbbbbbbb`, … — memiliki entropy sangat rendah dan termasuk pola pertama yang akan dicoba penyerang mana pun yang menargetkan kelas ini.
  - Jika seed dipilih dari ruang kecil (misalnya hanya angka hex “cantik”, tanggal, atau hash dari kata umum), maka mengganti mnemonic dengan hex tidak menyelamatkan apa pun; penyerang cukup memindai kelas seed berpola itu beserta semua path derivasi yang masuk akal (BIP32 root langsung, BIP44/49/84/86, dan indeks akun/address pertama).
- Kesimpulan: postingannya pada dasarnya benar sebagai observasi (“jalur tersembunyi tetap bocor bila seed-nya di bit kecil atau berpola”), dan tool generator-nya berguna justru untuk *mendemonstrasikan* bahaya itu pada wallet buatan sendiri.

## Bagian 12 — Bedah topik: ECDSA nonce reuse, R/S/Z/K, lattice, polynonce

### 12.1 Anatomi satu tanda tangan ECDSA

- Penandatangan memegang private key `d`. Untuk menandatangani pesan/transaksi dengan hash `z`:
  - pilih nonce rahasia sekali pakai `k` secara acak seragam di `[1, n−1]`,
  - hitung titik `R = k·G`; `r` adalah koordinat-x `R` modulo `n`,
  - hitung `s = k⁻¹ · (z + r·d) mod n`,
  - tanda tangan yang dipublikasikan adalah pasangan `(r, s)`.
- Satu tanda tangan = satu persamaan dengan dua rahasia (`k` dan `d`). Aman selama `k` rahasia, unik, dan tidak bias.

### 12.2 Jika k yang sama dipakai dua kali (nonce reuse) — private key jatuh dengan aljabar sekolah

- Dua tanda tangan dengan `k` sama akan memiliki `r` yang sama (karena `r` hanya bergantung pada `k`). Pengulangan ini terlihat oleh siapa pun dari data publik.
- Dari dua persamaan:
  - `s1 = k⁻¹(z1 + r·d)` dan `s2 = k⁻¹(z2 + r·d)` (mod n)
  - kurangkan: `k = (z1 − z2) · (s1 − s2)⁻¹ mod n`
  - substitusi balik: `d = (s1·k − z1) · r⁻¹ mod n`
- Tidak ada pencarian, tidak ada brute force. Biayanya dua invers modular — mikrodetik.
- Inilah fungsi “Reused R Calculator” dan “RSZK Calculator” RDK03, dan inilah yang berteriak di log vulnerability scanner-nya.
- Preseden terkenal di luar Bitcoin: kunci penandatanganan PlayStation 3 (2010) jatuh karena Sony memakai `k` statis. Di Bitcoin: gelombang Android 2013 (Bagian 10.3).

### 12.3 Jika k bocor sebagian / bias — Hidden Number Problem dan lattice

- Jika dari banyak tanda tangan diketahui bahwa `k` selalu kecil, atau beberapa bit teratasnya selalu nol, atau ada hubungan linear antar nonce, maka tiap tanda tangan memberi ketaksamaan / petunjuk parsial tentang `d`.
- Kumpulan petunjuk ini diformalkan sebagai Hidden Number Problem (Boneh–Venkatesan) dan diselesaikan dengan reduksi lattice (LLL/BKZ) — inilah arti label scanner “Short Nonce (Lattice)” dan “Polynonce (Linear)”.
- Riset nyata di bidang ini ada (misalnya analisis bias nonce pada implementasi tertentu, serangan timing Minerva / TPM-Fail pada perangkat lain), tetapi syarat datanya ketat: perlu banyak signature dari key yang sama dengan pola kebocoran yang konsisten. Sebuah label “POSSIBLE LEAK” dari sekali pemindaian address tidak membuktikan key bisa dipulihkan.

### 12.4 High-S dan malleability — yang sering dibesar-besarkan scanner

- Untuk tanda tangan `(r, s)`, pasangan `(r, n − s)` juga valid secara matematis. Sifat ini dulu memungkinkan pihak ketiga mengubah TXID transaksi yang belum terkonfirmasi (transaction malleability).
- Wallet modern selalu memakai low-S (`s ≤ n/2`) sesuai aturan standar (BIP62 yang kemudian menjadi aturan konsensus/standar di SegWit).
- Menemukan banyak transaksi High-S pada address lama **bukan** kebocoran private key. Menandainya “CRITICAL” di sebelah nonce reuse, seperti pada screenshot scanner RDK03 (High-S: 47 Tx), mencampurkan temuan kosmetik/historis dengan temuan fatal.

### 12.5 Peran RSZ Generator

- Tool yang mengekstrak `(r, s)` dari transaksi mentah dan menghitung `z` (hash yang ditandatangani, yang bergantung pada format transaksi dan sighash) adalah prasyarat semua analisis di atas.
- Ekstraksi ini adalah parsing data publik. CryptoDeepTools dan banyak pustaka open source melakukan hal yang sama (Bagian 20).

### 12.6 Mitigasi modern

- RFC6979: nonce deterministik yang diturunkan dari private key + pesan, menghilangkan ketergantungan pada RNG saat menandatangani.
- Wallet modern memakai RFC6979 atau skema Schnorr BIP340 (Taproot) dengan nonce yang dibangun hati-hati.
- Karena itu, populasi address yang benar-benar punya nonce reuse yang bisa dieksploitasi sebagian besar adalah address lama dari perangkat lunak lama — sekali lagi: targetnya adalah *sejarah implementasi yang buruk*, bukan Bitcoin masa kini.

## Bagian 13 — Bedah topik: WIF recovery (karakter hilang)

- Kasus sahnya: pemilik wallet mencetak / menyalin WIF dan sebagian karakter rusak atau hilang, sementara address tujuannya diketahui. Ini persis skenario BTCRecover dan tool “WIFSolver” di komunitas.
- Matematikanya kombinatorial murni: WIF memakai alfabet Base58 (58 simbol, tanpa `0 O I l`).
  - 1 karakter hilang: 58 kandidat.
  - 2 karakter: 58² = 3.364.
  - 3 karakter: 58³ = 195.112 — pada kecepatan tool dia (17,4 ribu/detik) selesai dalam hitungan detik, konsisten dengan screenshot-nya yang menemukan pola 3 karakter hilang.
  - 6 karakter: 58⁶ ≈ 3,8 × 10¹⁰ — sudah berhari-hari sampai bertahun-tahun pada kecepatan CPU itu.
  - 12 karakter: 58¹² ≈ 1,6 × 10²¹ — pada 17,4 ribu/detik butuh ±3 × 10⁹ tahun. Screenshot yang menampilkan percobaan 12 karakter menunjukkan *percobaan*, bukan keberhasilan yang masuk akal; klaim “BTC 500 finder” yang bertumpu pada melengkapi belasan karakter WIF dengan tool sekelas ini tidak kredibel (lihat juga Bagian 15).
- Checksum Base58Check (4 byte) dan pencocokan address target membuat verifikasi kandidat murah dan pasti.
- Batas etika yang jelas: tool ini sah dan berguna untuk WIF *milik sendiri* dengan kerusakan kecil. Ia tidak menjadi jalan masuk ke wallet orang lain yang WIF-nya tidak kamu miliki sama sekali.

## Bagian 14 — Bedah topik: Seed phrase / mnemonic recovery dan “lottery”

### 14.1 Struktur BIP39

- Mnemonic 12 kata meng-encode 128 bit entropy + 4 bit checksum; 24 kata meng-encode 256 bit + 8 bit checksum. Kata dipilih dari daftar resmi 2048 kata.
- Seed BIP32 diturunkan dari mnemonic (dan passphrase opsional) lewat PBKDF2-HMAC-SHA512 sebanyak 2048 putaran — sengaja diperlambat dibanding brainwallet, tetapi tetap tidak menyelamatkan frasa yang entropinya kecil sejak awal.

### 14.2 Recovery yang sah vs lottery yang sia-sia

- **Recovery (sah, realistis):** kamu memiliki hampir seluruh frasa milikmu sendiri.
  - 1 kata hilang dari 12: maksimal 2048 kandidat, dan checksum membuang ±15/16-nya; menyisakan ±128 kandidat valid untuk diperiksa di path derivasi standar. Sangat bisa dilakukan (inilah fungsi inti BTCRecover).
  - 2 kata hilang: ±4 juta kombinasi mentah sebelum checksum/path — masih bisa dengan GPU dan waktu.
  - Kata yang diketahui posisinya tetapi tidak pasti ejaannya / tertukar urutannya: ruangnya kecil dan terstruktur; BTCRecover memang dirancang untuk kelas kesalahan ini (typo, kata mirip, urutan tertukar).
- **Lottery (tidak realistis):** menghasilkan frasa acak valid lalu berharap frasa itu adalah wallet orang yang bersaldo. Peluangnya setara menebak private key acak (Bagian 6). Menu “Mnemonic Lucky Lottery” dan “Seed Phrase Balance Finder” RDK03, bila dipakai untuk frasa acak, adalah lotre dengan peluang ±1 / 2^128 (untuk 12 kata) per tiket.
- **EVM / Solana recovery:** prinsip identik; yang berbeda hanya skema derivasi (jalur BIP44 per koin, dan untuk Solana jalur derivasi khas `m/44'/501'/0'/0'` serta varian yang dipakai wallet populer seperti Phantom/Solflare). Tool “seed recovery” untuk chain lain tetap hanya realistis bila hampir seluruh frasa sudah diketahui pemiliknya.

## Bagian 15 — Bedah topik: Vanity, burn address, solo mining, BTC500

### 15.1 Vanity address search

- Menghasilkan key terus-menerus dan membuang yang address-nya tidak cocok dengan pola yang diinginkan (misalnya awalan `1Andi…`).
- Setiap karakter Base58 tambahan yang dipaksakan menaikkan biaya rata-rata ±58 kali lipat; pola Bech32 memiliki alfabet dan biaya per karakternya sendiri.
- Tool komunitas yang dikenal: VanitySearch (GPU, Jean-Luc Pons), oclvanitygen / vanitygen klasik, VanitySearch-Bitcrack fork.
- Aman bila generatornya ber-entropi penuh (lihat kegagalan Profanity, Bagian 10.4).

### 15.2 Burn address maker

- Alamat bakar adalah address valid-format yang secara praktis tidak diketahui private key-nya, biasanya karena dibuat dari string yang jelas (vanity buatan tangan dengan checksum yang dilengkapi belakangan, atau hash yang tidak punya key yang diketahui).
- Contoh paling terkenal: `1BitcoinEaterAddressDontSendf59kuE` — yang juga muncul di materi RDK03.
- BTC yang dikirim ke sana tidak dapat dibelanjakan siapa pun (termasuk “hunter”), dan situs blockchain explorer menandainya khusus. Menghitungnya sebagai “balance yang ditemukan” dalam daftar directory adalah benar secara tampilan dan salah secara ekonomi.

### 15.3 Solo mining dari browser

- Mining Bitcoin adalah perlombaan hash SHA256 ganda melawan hashrate jaringan global yang berada di orde ratusan exahash per detik.
- Klien browser dengan hashrate tampil 0 H/s memiliki peluang menemukan blok yang, untuk semua tujuan praktis, nol; “full reward block” tidak mengubah peluang itu.
- Daftar “pemenang mining realtime” yang ditampilkan tool semacam ini adalah data blok publik dari explorer, bukan hasil klien itu.
- Solo mining yang nyata dilakukan dengan perangkat ASIC dan perangkat lunak Stratum (misalnya penambang solo memakai ckpool solo) — tetap lotre, tetapi dengan tiket yang benar-benar tercetak.

### 15.4 “BTC 500 finder”

- Klaim: memulihkan sebuah address legendaris berisi 500 BTC dari WIF yang sebagian karakternya hilang, dengan tool CPU belasan ribu key/detik.
- Dengan belasan karakter hilang, ruang kandidatnya orde 10²¹ (Bagian 13). Tidak ada jalan pintas checksum yang mengubah orde itu, karena checksum hanya menyaring, bukan memprediksi.
- Tidak ditemukan dalam riset ini sumber primer tepercaya (disclosure, transaksi pengambilan, atau publikasi kriptografer) yang menguatkan klaim spesifik “500 BTC” tersebut. Perlakukan sebagai legenda pemasaran sampai ada bukti on-chain + metodologi yang bisa diverifikasi.


---

## Bagian 16 — Bedah topik: Scanner kerentanan transaksi

Scanner seperti “Bitcoin Transaction Security Analyzer” di situs RDK03 melakukan langkah-langkah berikut untuk address yang dimasukkan:

- Mengunduh riwayat transaksi address dari explorer/API publik.
- Untuk tiap transaksi keluar, mem-parse signature dan mengekstrak `r`, `s`, dan menghitung `z`.
- Memeriksa:
  - apakah nilai `r` yang sama muncul lebih dari sekali untuk key yang sama (nonce reuse — fatal, Bagian 12.2),
  - apakah `s` berada di paruh atas (High-S — historis/kosmetik, Bagian 12.4),
  - apakah nilai `r` menunjukkan nonce yang sangat kecil / berpola (kandidat lattice — butuh analisis lanjutan),
  - apakah ada hubungan linear antar nonce (klaim polynonce — paling spekulatif).

Penilaian atas contoh hasil di screenshot:

- “Total Transactions: 50 Tx” — masuk akal untuk address lama yang aktif.
- “Nonce Reuse Status: CRITICAL” + log yang menampilkan R yang sama antar TXID — bila TXID dan R yang ditampilkan itu asli, temuan ini *dapat diverifikasi siapa pun* dari data publik, dan memang berarti private key address itu dapat dihitung. Catatan penting: address-address terkenal yang sudah lama bocor dengan cara ini biasanya sudah kosong; scanner menemukan *sejarah* kebocoran, bukan harta yang menunggu.
- “High-S Malleability: 47 Tx” — bukan kebocoran key (Bagian 12.4).
- “Lattice Candidates: 0” — scanner-nya sendiri mengakui tidak ada kandidat.
- “Polynonce Alert: POSSIBLE LEAK” — label tanpa bukti lanjutan; dalam makalah sungguhan, klaim seperti ini wajib disertai konstruksi lattice dan hasil reduksinya.

Kesimpulan: scanner audit untuk address *milik sendiri* adalah alat pertahanan yang sah (“apakah wallet lamaku bocor?”). Dipakai untuk memilih target address orang lain, ia adalah langkah pertama rantai pencurian — konteks pemakaianlah yang menentukan karakternya.

## Bagian 17 — Bedah topik: Multi-chain finder (ETH, LTC, SOL, TRX, EVM)

- Hampir semua chain populer memakai kurva yang sama (secp256k1 untuk Bitcoin, Ethereum/EVM, Litecoin, Tron; ed25519 untuk Solana dengan skema derivasinya sendiri).
- Karena itu “menambah chain” pada scanner semacam ini sebagian besar adalah menambah:
  - format address (hex `0x…` untuk EVM, Base58 untuk Tron/Solana, awalan `L` untuk Litecoin, dan seterusnya),
  - jalur derivasi per chain,
  - endpoint API saldo per chain.
- Kerentanan yang dicari tetap kelas yang sama: entropy lemah saat pembuatan, passphrase manusia, seed hilang sebagian milik sendiri.
- Kasus lintas-chain yang nyata: Milk Sad dan Trust Wallet berdampak ke banyak chain sekaligus karena keduanya menyerang *entropy bersama* sebelum derivasi per chain. Itulah alasan daftar “wallet finder per chain” selalu tampak panjang padahal mesin di baliknya satu.

## Bagian 18 — Direktori situs

Catatan: alamat situs diberikan sebagai bahan riset. Kehadiran sebuah situs di daftar ini bukan rekomendasi untuk memasukkan rahasia apa pun ke dalamnya. Jangan pernah mengetik seed phrase / private key milikmu ke situs mana pun.

### 18.1 Directory private key

- **keys.lol** — dibuat Sjors Ottjes (kontributor Bitcoin Core). 128 key per halaman, key pertama halaman `p` = `(p−1)×128`, dengan penanda saldo/riwayat per address (compressed + uncompressed). Terinspirasi Directory.io yang kini mati. Tujuan pembuatnya bersifat edukasi/demonstrasi.
- **privatekeys.pw** — directory serupa untuk Bitcoin dan Ethereum, plus tracker Bitcoin Puzzle yang menjadi rujukan status/hadiah per nomor, dan halaman statistik. Sering dikutip pers saat ada puzzle yang terpecahkan.
- **privatekeyfinder.io dan klon-klon sejenis** — banyak situs peniru dengan model iklan / invite. Kualitas dan kejujurannya beragam; beberapa murni menyalin konsep directory dan menambahkan pop-up dramatis.
- **RDK03 (rdk03database.blogspot.com)** — subjek dokumen ini; directory + puluhan tool dalam tema Blogspot, akses invite.

### 18.2 Tracker dan pool Bitcoin Puzzle

- **btcpuzzle.info** — pool solo (#71, antrean #72/#73) dan pool berbagi Kangaroo (#140), tracker progres per rentang, FAQ, dan test pool Puzzle #38 untuk latihan. Klien pool-nya open source (bitcrackrandomiser).
- **privatekeys.pw/puzzle (halaman puzzle di privatekeys.pw)** — tabel status per nomor: rentang hex, address, hadiah, status terpecahkan dan transaksi pengambilannya.
- **writteninbitcoin.com** — arsip/kronik puzzle dan artefak on-chain lain, termasuk halaman per nomor puzzle dengan fakta hadiah dan tanggal pengambilan.
- **cryptographyserver.online** — halaman kronik “~1000 BTC Bitcoin Challenge” yang merangkum sejarah transaksi pencipta (2015, 2017, 2019, 2023) dan daftar nomor terpecahkan.

### 18.3 Explorer dan API saldo (mesin di balik semua “realtime checker”)

- **mempool.space** — explorer + API publik, juga menyediakan pengiriman transaksi privat ke penambang lewat layanan terkaitnya (dipakai solver puzzle untuk menghindari bajak mempool).
- **blockstream.info** — explorer + API Esplora.
- **blockchain.com/explorer (dahulu blockchain.info)** — explorer dari penyedia wallet yang sama yang terlibat sejarah Randstorm.
- **blockchair.com** — explorer multi-chain dengan API dan pencarian massal.
- **etherscan.io / solana explorer / tronscan** — padanan untuk EVM, Solana, Tron yang dipakai finder multi-chain.

### 18.4 Checker kerentanan untuk pemilik wallet

- **keybleed.com** — disediakan terkait disclosure Randstorm agar pemilik wallet era 2011–2015 bisa memeriksa kerentanan wallet *miliknya* (berbasis address publik).
- **milksad.info** — situs disclosure resmi kasus Milk Sad: ringkasan CVE-2023-39910, penjelasan teknis, FAQ migrasi dana, dan daftar versi terdampak.
- **btcrecover dan dokumentasinya (btcrecover.readthedocs.io)** — bukan situs checker, tetapi dokumentasi recovery milik sendiri yang paling lengkap.

## Bagian 19 — Direktori generator wallet

### 19.1 Generator bersejarah yang terkait kerentanan

- **bitaddress.org** — generator paper wallet di browser, sangat populer era 2011–2015. Versi-versi sejarahnya memakai tumpukan JavaScript yang sama dengan yang dibahas Randstorm; versi-versi berikutnya menambahkan entropi gerakan mouse/keyboard dan Web Crypto. Sering disebut dalam daftar notifikasi Unciphered.
- **BrainWallet.org (mati)** — generator brainwallet klasik yang mempopulerkan SHA256(passphrase). Sudah tidak beroperasi; namanya hidup sebagai peringatan.
- **Blockchain.info web wallet (era 2011–2015)** — wallet web terbesar era itu; pembuatan key di browser dengan BitcoinJS adalah konteks utama Randstorm. Layanan modernnya (Blockchain.com) adalah produk yang berbeda generasi.
- **Coinpunk, QuickCoin, dan proyek BitcoinJS seangkatan** — disebut dalam liputan Randstorm sebagai sesama pemakai library terdampak; sebagian besar sudah mati.
- **Libbitcoin Explorer `bx`** — tool baris perintah pengembang; perintah `bx seed`-nya adalah subjek Milk Sad (Bagian 10.1). Bukan generator yang ditujukan untuk end-user, tetapi tetap dipakai orang untuk membuat wallet.

### 19.2 Generator / wallet modern yang menjadi rujukan mitigasi

- **Bitcoin Core** — implementasi referensi; pembuatan key dengan RNG sistem operasi.
- **Electrum** — wallet desktop veteran; seed dibuat lokal dengan entropi sistem.
- **Sparrow Wallet, BlueWallet, Blockstream Green** — wallet modern yang terawat.
- **Hardware wallet (Ledger, Trezor, Coldcard, dan lain-lain)** — key dibuat dan disimpan di perangkat; yang relevan dari klaim “kasus Coldcard” Ahmad adalah: sampai riset ini dibuat, tidak ditemukan disclosure primer yang menguatkan pola spesifik “lompatan tiap 1 juta” yang ia sebut. Klaim tentang perangkat tertentu wajib menunggu advisory resmi vendor / peneliti (Bagian 30).
- **Ian Coleman BIP39 tool (iancoleman.io/bip39)** — tool edukasi derivasi mnemonic yang sangat dikenal; hanya aman dipakai offline untuk belajar, jangan pernah mengetik seed bernilai ke versi online-nya.

## Bagian 20 — Direktori tool open source yang nyata dipakai komunitas

Daftar ini adalah peta lanskap, bukan tutorial pemakaian. Semua tool di bawah memiliki penggunaan riset/recovery yang sah; beberapa juga disalahgunakan, yang merupakan alasan dokumen ini menekankan konteks izin.

### 20.1 Recovery milik sendiri

- **BTCRecover (github.com/3rdIteration/btcrecover)** — standar emas recovery open source: password wallet (Bitcoin Core, Electrum, dan banyak format lain), seed BIP39 dengan kata hilang/typo/tertukar, passphrase BIP39 yang terlupa sebagian. Mendukung akselerasi GPU.
- **hashcat** — cracker hash generik; mode untuk hash wallet tertentu dipakai pemilik untuk menguji kandidat password wallet-nya sendiri.
- **John the Ripper (jumbo)** — setara hashcat untuk banyak format, termasuk skrip ekstrak hash wallet Bitcoin (`bitcoin2john`).

### 20.2 Brainwallet / low-entropy research

- **Brainflayer (github.com/ryancdotorg/brainflayer)** — cracker brainwallet DEF CON 23 oleh Ryan Castellucci, memakai bloom filter address target untuk pengujian offline cepat. Basis riset “Bitcoin Brain Drain”.

### 20.3 Pencarian rentang dan puzzle (GPU)

- **BitCrack (github.com/brichard19/BitCrack)** — pencari key GPU (CUDA/OpenCL) untuk address target di rentang tertentu; banyak fork (mis. fork ilkerccom untuk pool).
- **VanitySearch (github.com/JeanLucPons/VanitySearch)** — pencari GPU yang bisa dipakai untuk pola vanity maupun pencarian target di rentang; basis beberapa solver puzzle.
- **KeyHunt (github.com/albertobsd/keyhunt)** — pencari CPU/GPU dengan mode brute force, BSGS (baby-step giant-step), dan mode puzzle.
- **Kangaroo (github.com/JeanLucPons/Kangaroo)** — implementasi Pollard’s Kangaroo untuk ECDLP interval; senjata utama puzzle kelipatan 5 yang public key-nya terungkap.
- **RCKangaroo (oleh RetiredCoder)** — implementasi Kangaroo GPU yang lebih cepat (klaim orde 8 miliar operasi/detik pada RTX 4090 dalam literatur pool), dipakai memecahkan puzzle-puzzle tinggi terbaru.
- **bitcrackrandomiser (github.com/ilkerccom/bitcrackrandomiser)** — klien pool btcpuzzle.info yang membagi dan mengacak alokasi rentang.

### 20.4 Analisis signature dan kurva

- **CryptoDeepTools (github.com/demining/CryptoDeepTools)** — kumpulan skrip kriptanalisis blockchain: ekstraksi RSZ, konversi pubkey→address, Kangaroo, endomorphism secp256k1, analisis brainwallet, dan modul-modul serangan ECDSA yang dikenal dari literatur.
- **ecctools / alat BSGS albertobsd** — utilitas kurva untuk riset ECDLP interval.
- **SageMath / PARI/GP + pustaka lattice (fplll)** — perangkat yang dipakai riset Hidden Number Problem / reduksi lattice yang sesungguhnya (jauh dari “satu klik”).

### 20.5 Generator vanity

- **VanitySearch** (lihat 20.3), **oclvanitygen**, dan penerus-penerusnya. Kontras dengan **Profanity** (Bagian 10.4) yang kini menjadi contoh anti-pola.

## Bagian 21 — Direktori komunitas, forum, pool, dan peneliti

- **Bitcointalk — thread Bitcoin Puzzle (topic 1306983)** — arsip diskusi utama sejak Des 2015; di sinilah pencipta (`saatoshi_rising`) muncul pada 2017, dan di sinilah solver mengumumkan / memperdebatkan hasil. Jumlah balasan belasan ribu.
- **Bitcointalk — thread pool solo puzzle (topic 5454194)** — pengumuman dan tanya jawab btcpuzzle.info untuk #66/#67/#68.
- **btcpuzzle.info community** — operator pool `ilkerccom`; pekerja pool menyumbang hashrate GPU dan menerima alokasi rentang.
- **Unciphered** — firma recovery komersial yang menemukan dan men-disclose Randstorm secara bertanggung jawab; juga menyediakan Keybleed.
- **Tim Milk Sad** — peneliti independen yang mendokumentasikan CVE-2023-39910 di milksad.info dengan disclosure terkoordinasi.
- **Ledger Donjon** — tim keamanan perangkat keras Ledger; penulis analisis Trust Wallet dan beberapa analisis generator entropy lain.
- **Ryan Castellucci** — peneliti brainwallet (Brainflayer, DEF CON 23).
- **Jean-Luc Pons** — pengembang VanitySearch dan Kangaroo yang menjadi tulang punggung komunitas puzzle.
- **RetiredCoder** — pengembang RCKangaroo; tercatat dalam kronik tracker sebagai pemecah puzzle tinggi (termasuk #135 menurut liputan 2026).
- **Large Bitcoin Collider (LBC)** — komunitas pemindai terdistribusi (Bagian 5.4).
- **Komunitas Facebook Indonesia di sekitar RDK03** — dari thread yang dikirim Andi, pola interaksinya adalah: penonton awam kagum, satu penanya teknis (Kia Black) menekan pertanyaan yang benar, dan penjual menjawab setengah teknis setengah rahasia dagang. Pola ini umum di pemasaran tool abu-abu di banyak negara.

## Bagian 22 — Fenomena sweeper bot

- Wallet lemah yang address-nya diketahui publik (brainwallet terkenal, key kecil, address puzzle yang sedang diklaim, address Milk Sad yang bocor) dipantau terus-menerus oleh bot banyak pihak.
- Begitu dana masuk ke address seperti itu, bot yang memegang key-nya (atau yang bisa menghitung key-nya) langsung membuat transaksi penyapu dengan fee kompetitif. Untuk brainwallet populer, waktu antara deposit dan penyapuan terukur dalam detik.
- Konsekuensi praktis:
  - “Menemukan” wallet lemah lama hampir selalu berarti menemukan address yang *sudah* kosong dan sudah diperebutkan bertahun-tahun.
  - Address lemah yang masih berisi dana biasanya berisi dust yang sengaja ditinggalkan / dikirim orang iseng (“rame yang buang ke sini” pada caption Ahmad konsisten dengan fenomena ini).
  - Setiap klaim puzzle / sweeping yang disiarkan ke mempool publik berisiko dibajak front-runner (Bagian 8.4).

## Bagian 23 — Penilaian: tool RDK03 nyata atau fiksi?

Penilaian berlapis:

- **Nyata sebagai perangkat lunak:** situs dan program desktopnya ada, berjalan, menghasilkan address yang benar secara kriptografis, dan mengecek saldo lewat API publik. Tidak ada indikasi UI-nya sekadar gambar.
- **Nyata sebagai kompilasi teknik publik:** hampir setiap menunya punya padanan open source / riset yang terdokumentasi di Bagian 20. Ia tidak menunjukkan satu pun teknik yang belum dikenal komunitas.
- **Tidak terbukti sebagai mesin penemu yang efektif:** tidak ada dalam materi yang dikirim bukti yang bisa diverifikasi independen berupa: address hasil temuan *acak* (bukan kelas lemah terkenal), TXID pengambilan, dan metodologi yang bisa direproduksi. Pop-up dan tangkapan layar bukan bukti semacam itu.
- **Menyesatkan sebagai pemasaran:** istilah “database”, “full”, “semua BTC ada di situ”, fitur solo mining browser, BTC500, dan scanner polynonce sekali klik semuanya menggelembungkan kesan kemampuan jauh melampaui fisika ruang key 2^256 dan matematika kombinatorial yang berlaku.
- **Kemungkinan asal “temuan” yang ditampilkan:** key kecil / halaman awal directory, brainwallet dari passphrase yang sudah lama diperebutkan, address-address lemah terkenal yang masih menerima dust, dan (untuk vulnerability scanner) address lama yang kebocoran R-nya memang tercatat publik. Semua itu konsisten dengan seluruh bukti visual yang tersedia, tanpa perlu mengasumsikan kemampuan baru apa pun.

## Bagian 24 — Legalitas dan wilayah abu-abu

Catatan: ini ringkasan pemahaman umum, bukan nasihat hukum.

- **Membuat, mempelajari, dan mempublikasikan riset** tentang teknik-teknik ini, dengan data sintetis / milik sendiri / dengan izin, adalah aktivitas keamanan yang sah dan dilindungi norma riset di banyak yurisdiksi.
- **Mengakses dan membelanjakan isi wallet tanpa hak** memenuhi unsur akses ilegal dan pencurian pada umumnya:
  - Indonesia: ketentuan akses tanpa hak dalam UU ITE (Pasal 30 dan sanksi terkaitnya, sebagaimana diubah) dan ketentuan pencurian dalam KUHP dapat relevan; penggunaan hasil kejahatan menambah risiko pencucian uang (UU TPPU).
  - Yurisdiksi lain memiliki padanan serupa (computer fraud / unauthorized access dan theft).
- **Status dormant tidak mengubah kepemilikan.** Tidak ada doktrin “wallet tak bertuan” di blockchain yang memindahkan hak milik kepada penemu private key. Berbeda dengan Bitcoin Puzzle, di sana pencipta *sengaja dan terbuka* menawarkan dana sebagai hadiah pemecahan — itulah izinnya.
- **Disclaimer penjual tidak mengikat hukum.** Kalimat “hanya untuk recovery yang sah, penyalahgunaan bukan tanggung jawab kami” tidak melindungi penjual yang memasarkan kemampuan berburu wallet orang, dan tidak melindungi pembeli yang memakainya demikian.
- **Menjual akses invite** memperberat posisi penjual: dari “membagikan riset” menjadi “mengoperasikan / memfasilitasi sarana” dalam pembacaan yang merugikan.
- **Zona yang benar-benar sah untuk kita:** recovery wallet milik sendiri; audit wallet sendiri / dengan izin tertulis; eksperimen testnet/regtest dan data sintetis; tantangan yang memang dibuat sebagai hadiah publik (Puzzle); pelaporan kerentanan kepada pemilik/vendor (responsible disclosure).

## Bagian 25 — Apakah Ahmad Raj “crypto hunter”?

- Ya, dengan kualifikasi. Istilah yang paling akurat di literatur komunitas: **weak-wallet hunter** — pemburu wallet ber-entropi lemah — yang juga merangkap **puzzle hunter** dan **penjual tool**.
- Ia bukan:
  - bukan penambang (fitur mining-nya tidak berarti),
  - bukan pemecah kriptografi (tidak ada primitive yang ia pecahkan),
  - bukan peneliti disclosure (tidak ada publikasi teknis, tidak ada notifikasi korban, produknya tertutup dan berbayar).
- Ia adalah bagian dari ekonomi lama yang nyata: orang-orang yang memelihara daftar kelas wallet lemah, menjalankan scanner terus-menerus, dan memperebutkan sisa dana dengan sweeper bot lain.

## Bagian 26 — Bisakah tool yang sama dibuat? Apa yang akan dan tidak akan kita buat

- Secara rekayasa: ya, klon antarmuka dan fungsi-fungsi standarnya (directory, konverter, derivasi address, pemeriksa saldo via API, recovery kerusakan kecil untuk data milik sendiri, auditor signature baca-saja) adalah pekerjaan pemrograman biasa dengan pustaka kriptografi yang tersedia.
- Yang tidak akan kita buat di lab ini:
  - scanner mainnet yang dirancang untuk menemukan dan mengambil isi wallet orang lain,
  - daftar target address bersaldo milik pihak lain untuk disapu,
  - otomatisasi pengurasan / sweeping dalam bentuk apa pun.
- Yang akan kita buat (dan sudah dimulai bersamaan dengan dokumen ini):
  - repositori forensik edukasi dengan eksperimen yang bisa diverifikasi pada data sintetis dan testnet,
  - kalkulator dan simulator yang membuktikan *kenapa* kelas lemah bisa jatuh dan kelas normal tidak,
  - auditor baca-saja untuk address milik sendiri,
  - catatan riset terstruktur per kerentanan, dengan sumber.

## Bagian 27 — Rencana lab forensik legal deyman12/crypto-forensics-lab

Struktur awal yang dibangun bersamaan dengan dokumen ini:

- `README.md` — pintu masuk repo, ringkasan temuan, peta eksperimen, peringatan etika.
- `ETHICS.md` — batasan proyek: milik sendiri / izin / testnet / puzzle saja.
- `docs/RDK03-BEDAH-LENGKAP.md` — dokumen ini.
- `experiments/00-keyspace-math/` — kalkulator probabilitas dan skala keyspace (berapa lama pada kecepatan tertentu, peluang tabrakan dengan address bersaldo, perbandingan ruang penuh vs ruang lemah 32/48 bit).
- `experiments/01-weak-wallet-simulator/` — membuat wallet lemah *sintetis milik lab* (brainwallet dari passphrase kamus buatan lab, seed PRNG 32-bit ala Milk Sad) di ruang lokal tanpa jaringan, lalu menunjukkan wallet yang sama ditemukan kembali hanya dari daftar address-nya — seluruhnya dengan dana bohongan yang tidak pernah ada.
- `experiments/02-nonce-reuse-auditor/` — membuat tanda tangan ECDSA sintetis milik lab, termasuk sepasang tanda tangan yang sengaja memakai nonce yang sama, lalu auditor mendeteksi R yang berulang dan memulihkan key *sintetis lab itu sendiri* untuk membuktikan matematikanya.
- `tools/keyspace_calculator.py` — utilitas baris perintah untuk perhitungan Bagian 6.
- `tests/` — pengujian otomatis yang membuktikan angka dan derivasi di eksperimen sesuai vektor uji yang diketahui publik (misalnya private key 1 → address yang terdokumentasi).

Ronde riset berikutnya — status per 9 Des 2026, ronde ini SELESAI dikerjakan dan terverifikasi di repo yang sama:

- Reproduksi mini Randstorm di ruang sintetis: SELESAI sebagai `experiments/03-randstorm-mini/` — generator MWC1616 yang di-seed timestamp, dan serangan replay yang menemukan kembali key wallet lab dari jendela ±1000 detik (ditemukan setelah 1.778 kandidat, key cocok persis). Tanpa address mainnet mana pun sebagai target.
- Studi interval ECDLP pada rentang kecil buatan lab: SELESAI sebagai `experiments/04-interval-ecdlp/` — puzzle mini milik lab dipecahkan dengan BSGS (24 dan 30 bit) dan Pollard Kangaroo (22 bit), mengukur hukum skala √rentang secara empiris (30 bit: ±31.743 langkah vs rata-rata brute force 268 juta key).
- Kajian recovery untuk skenario milik sendiri: SELESAI sebagai `experiments/05-own-mnemonic-recovery/` — wallet BIP39 lab dengan 1 kata diblankan berhasil dipulihkan: filter checksum menyaring 2048 kata menjadi 114 kandidat, dan kata yang hilang ditemukan lewat derivasi BIP32/BIP44 terhadap address pertama wallet itu sendiri.
- Infrastruktur repo juga dilengkapi pada ronde yang sama: GitHub Actions CI (Python 3.10–3.12), template issue/PR, Dependabot untuk Actions, CONTRIBUTING, SECURITY, label dan milestone, serta release bertag.

## Bagian 28 — Glosarium lengkap

- **Address:** representasi hash public key (atau script) sebagai tujuan pembayaran.
- **Base58Check:** encoding dengan checksum yang dipakai address legacy dan WIF; alfabetnya membuang karakter ambigu `0 O I l`.
- **Bech32 / Bech32m:** encoding address SegWit (`bc1q…`) dan Taproot (`bc1p…`).
- **BIP32:** derivasi wallet hierarkis deterministik (HD) dari satu master seed.
- **BIP39:** standar mnemonic 12/18/24 kata dari daftar 2048 kata + checksum + derivasi seed PBKDF2.
- **BIP44 / 49 / 84 / 86:** standar jalur derivasi untuk Legacy / Nested SegWit / Native SegWit / Taproot.
- **Bloom filter:** struktur data probabilistik untuk memeriksa keanggotaan himpunan dengan sangat cepat (dipakai Brainflayer untuk daftar address target).
- **Brainwallet:** wallet yang private key-nya adalah hash dari frasa pilihan manusia.
- **Brute force:** mencoba semua kandidat di suatu ruang secara sistematis.
- **Burn address:** address tanpa private key yang diketahui; dana yang masuk hilang permanen.
- **BSGS (baby-step giant-step):** algoritma ECDLP interval dengan waktu/memori sekitar √rentang.
- **Checksum:** data verifikasi pendek yang menyaring kandidat salah (WIF 4 byte, BIP39 4–8 bit).
- **CSPRNG:** generator acak yang aman untuk kriptografi.
- **Derivation path:** rute indeks BIP32, misalnya `m/84'/0'/0'/0/0`.
- **Directory (key directory):** situs yang menampilkan key per “halaman” yang dihitung saat diminta.
- **Dormant wallet:** address yang lama tidak bergerak; status ini tidak mengatakan apa-apa soal kekuatan key atau kepemilikan.
- **ECDLP:** masalah logaritma diskret kurva eliptik; fondasi keamanan arah mundur Bitcoin.
- **ECDSA:** skema tanda tangan Bitcoin pra-Taproot, memakai nonce `k` dan menghasilkan `(r, s)`.
- **Entropy:** ukuran ketidakpastian sebenarnya dari proses pembuatan rahasia, dalam bit.
- **Front-running / penggantian mempool:** pihak lain menyalin dan mengganti transaksimu yang belum terkonfirmasi dengan fee lebih tinggi.
- **Hash160:** `RIPEMD160(SHA256(x))`, hash di balik address P2PKH.
- **Hidden Number Problem:** masalah memulihkan rahasia dari banyak petunjuk parsial tentang nonce; diselesaikan dengan lattice.
- **High-S:** tanda tangan dengan `s` di paruh atas rentang; isu malleability historis, bukan kebocoran key.
- **Kangaroo (Pollard’s lambda):** algoritma ECDLP untuk key yang diketahui berada di interval tertentu, dengan public key diketahui.
- **Lattice / LLL / BKZ:** metode matematika untuk menemukan vektor pendek dalam kisi multidimensi; dipakai pada serangan nonce bias.
- **Legacy (P2PKH):** format address tertua, awalan `1`.
- **Low-S:** normalisasi `s ≤ n/2` yang dipakai wallet modern.
- **Mempool:** antrean transaksi yang disiarkan dan belum masuk blok.
- **Mersenne Twister (mt19937):** PRNG cepat yang tidak aman untuk kriptografi; subjek Milk Sad.
- **Mnemonic:** lihat BIP39.
- **MWC1616:** generator multiply-with-carry di balik `Math.random()` V8 era Randstorm.
- **Nonce (`k`):** rahasia sekali pakai dalam pembuatan tanda tangan ECDSA.
- **P2PKH / P2SH / P2WPKH / P2TR:** format-format address: Pay-to-Public-Key-Hash, Pay-to-Script-Hash, Pay-to-Witness-Public-Key-Hash, Pay-to-Taproot.
- **Passphrase (BIP39 passphrase):** kata sandi opsional tambahan di luar mnemonic; berbeda total dari brainwallet karena mnemonic-nya sendiri ber-entropi kuat.
- **Pollard’s Rho:** keluarga algoritma tabrakan untuk masalah diskret log / faktorisasi.
- **Polynonce:** klaim hubungan polinomial/linear antar nonce di banyak tanda tangan; label scanner yang memerlukan pembuktian lattice.
- **Private key:** angka rahasia `k` di `[1, n)`.
- **PRNG:** generator angka semu-acak (belum tentu aman kriptografis).
- **Public key:** titik kurva `P = k·G`, dengan koordinat (X, Y).
- **Puzzle (Bitcoin Puzzle):** tantangan publik 2015 dengan key sengaja diperkecil per nomor.
- **R / S / Z:** komponen tanda tangan: `r` dari nonce, `s` nilai tanda tangan, `z` hash pesan yang ditandatangani.
- **Randstorm:** kumpulan bug entropy BitcoinJS/JSBN/browser 2011–2015 (Bagian 7).
- **RFC6979:** pembuatan nonce ECDSA deterministik yang aman.
- **Schnorr (BIP340):** skema tanda tangan Taproot.
- **secp256k1:** kurva eliptik Bitcoin: `y² = x³ + 7` di medan prima tertentu, dengan orde `n` dan generator `G`.
- **Seed:** byte induk dari mana wallet HD diturunkan.
- **Stratum:** protokol komunikasi penambang dengan pool/server mining.
- **Sweeper bot:** program pemantau yang otomatis mengosongkan address lemah begitu berisi dana.
- **Testnet / Regtest / Signet:** jaringan uji Bitcoin tanpa nilai ekonomi; tempat eksperimen yang benar.
- **UTXO:** keluaran transaksi yang belum dibelanjakan; “saldo” address adalah gabungan UTXO-nya.
- **Vanity address:** address yang dicari sampai cocok dengan pola yang diinginkan.
- **WIF:** Wallet Import Format, encoding Base58Check dari private key.
- **Wordlist:** daftar kandidat kata/frasa untuk pengujian kamus (mis. daftar password bocor).

## Bagian 29 — Sumber dan bacaan lanjutan

Sumber primer dan sekunder utama yang dipakai menyusun dokumen ini (diakses Desember 2026):

- Unciphered — publikasi disclosure Randstorm (Nov 2023) dan FAQ-nya; liputan Kaspersky Daily, Dark Reading, TechTarget, The Hacker News atas disclosure yang sama.
- Situs disclosure Milk Sad — milksad.info (ringkasan CVE-2023-39910, penjelasan teknis, FAQ); entri CVE-2023-39910 di Tenable / OSV / VulnDB; analisis Zellic tentang CSPRNG dan Milk Sad.
- Kronik Bitcoin Puzzle — privatekeys.pw (tracker per nomor), btcpuzzle.info (status pool dan progres rentang), writteninbitcoin.com (halaman per nomor), CoinTribune (kronik “The hunt for keys since 2015”), cryptographyserver.online (riwayat transaksi pencipta).
- Thread Bitcointalk — topic 1306983 (puzzle), topic 5454194 (pool solo btcpuzzle), topic 5147514 (keys.lol dan Large Bitcoin Collider).
- Analisis directory — drwx.zip “The Database of All Bitcoin Private Keys Is a Magic Trick”, CryptoNews tentang keys.lol, catatan Arnaud Brousseau tentang keys.lol, CryptoSlate tentang keys.lol dan LBC.
- Riset brainwallet — presentasi DEF CON 23 Ryan Castellucci (Brainflayer), makalah “The Bitcoin Brain Drain” (Vasek dkk.), liputan Fast Company, glosarium Spark/Nuri tentang brainwallet.
- ECDSA nonce — ecdsa.com (penjelasan nonce reuse), catatan Universitas Scholarium “The Number Used Once”, referensi algoritma Hidden Number Problem.
- Dokumentasi tool — repositori GitHub BTCRecover, Brainflayer, BitCrack, VanitySearch, Kangaroo, KeyHunt, CryptoDeepTools, bitcrackrandomiser.
- Materi primer subjek — video, screenshot, caption, dan thread komentar RDK03 / Ahmad Raj yang dikirim Andi pada 9 Des 2026 (file-file di arsip percakapan ini).

## Bagian 30 — Catatan ketidakpastian dan hal yang belum terverifikasi

- Klaim lisan Ahmad soal “kasus hardware wallet Coldcard yang bocor … cuma lompatan tiap 1 juta”: tidak ditemukan disclosure primer (advisory vendor / publikasi peneliti / CVE) yang cocok dengan deskripsi itu selama riset ini. Bisa jadi ia merujuk rumor komunitas, kasus perangkat lain, atau mengarang. Jangan kutip sebagai fakta.
- Klaim “BTC 500”: tidak ditemukan bukti primer (Bagian 15.4).
- Angka entropi efektif Randstorm “sekitar 48 bit”: berasal dari analisis sekunder atas jalur tertentu; Unciphered sendiri menekankan variasi besar antar versi dan era, dan tidak menerbitkan satu angka tunggal. Yang kokoh adalah ordenya: puluhan bit, bukan 256 bit.
- TXID / R pada screenshot vulnerability scanner tidak diverifikasi ulang satu per satu ke explorer dalam ronde ini; penilaian dokumen ini bersyarat (“bila asli, maka dapat diverifikasi siapa pun”).
- Kepemilikan dan identitas hukum di balik akun “Ahmad Raj / RDK03”, serta apakah ada pembeli yang benar-benar menerima akses invite dan hasil apa pun, berada di luar jangkauan materi yang tersedia.
- Harga, status puzzle, dan statistik pool adalah potret saat riset (Desember 2026) dan akan berubah; nomor puzzle dan status terpecahkannya harus selalu dicek ulang ke tracker langsung sebelum dikutip.

— Akhir dokumen —
