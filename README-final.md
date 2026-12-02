# 🛡️ Sosmed Security Checker

Aplikasi sederhana untuk mengecek kekuatan kata sandi serta memberikan tips keamanan akun media sosial. Cocok untuk edukasi keamanan digital bagi pemula. Berjalan 100% lokal — kata sandi yang kamu masukkan tidak dikirim ke mana pun.

![Demo](demo.gif)

## ✨ Fitur

- ✅ Cek kekuatan kata sandi dengan penilaian **lemah / sedang / kuat**
- ✅ Penilaian dari panjang serta kombinasi huruf, angka, dan simbol
- ✅ Tips keamanan akun setelah hasil ditampilkan
- ✅ Mode interaktif yang mudah digunakan
- ✅ Tidak membutuhkan library tambahan (murni pustaka standar Python)

## 📦 Instalasi

```bash
pip install pemeriksa-keamanan-sosmed
```

Butuh Python 3.6 atau lebih baru.

## 🚀 Cara Menggunakan

Setelah terinstal, jalankan perintah:

```bash
pemeriksa-keamanan-sosmed
```

Program akan meminta kata sandi yang ingin diperiksa, lalu menampilkan kekuatannya beserta tips keamanan akun.

Sebagai pustaka, fungsinya juga bisa diimpor:

```python
from keamanan_sosmed import cek_kekuatan_sandi

print(cek_kekuatan_sandi("abc123"))         # sedang
print(cek_kekuatan_sandi("abc1234567!"))    # kuat
```

Dari sumber (repo ini):

```bash
git clone https://github.com/Nuzuli/sosmed-security-checker-.git
cd sosmed-security-checker-
python keamanan_sosmed.py
```

## 🧪 Menjalankan Tes

```bash
pip install pytest
pytest tests/ -v
```

## 📁 Struktur Proyek

```
sosmed-security-checker/
├── keamanan_sosmed.py            # modul utama + mode interaktif
├── tests/
│   └── test_keamanan_sosmed.py
├── pyproject.toml
├── requirements.txt
├── CHANGELOG.md
└── README.md
```

## Penulis

Nuzuli

## Lisensi

MIT — lihat file [LICENSE](LICENSE).
