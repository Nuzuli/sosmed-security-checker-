"""Pemeriksa keamanan kata sandi media sosial.

Fungsi utama: cek_kekuatan_sandi(sandi) -> "lemah" | "sedang" | "kuat".
deteksi_pola_umum(sandi) mengembalikan daftar pola kata sandi umum yang
terdeteksi (daftar lokal kecil, 100% offline — tidak ada data yang dikirim
ke mana pun dan tidak ada basis data kebocoran yang dihubungi).
Jalankan sebagai program untuk mode interaktif:
    python keamanan_sosmed.py
atau lewat perintah `pemeriksa-keamanan-sosmed` setelah pip install.
"""

import re

# Kata sandi yang paling umum dipakai (global + Indonesia). Daftar kecil
# yang ditulis tangan untuk edukasi, bukan data kebocoran.
SANDI_UMUM = frozenset(
    {
        "123456",
        "123456789",
        "12345678",
        "12345",
        "123123",
        "111111",
        "000000",
        "654321",
        "password",
        "qwerty",
        "admin",
        "letmein",
        "iloveyou",
        "welcome",
        "monkey",
        "dragon",
        "football",
        "sunshine",
        "princess",
        "superman",
        "bismillah",
        "indonesia",
        "jakarta",
        "sayang",
        "cinta",
        "rahasia",
        "katasandi",
        "masuk",
        "garuda",
        "merdeka",
        "pancasila",
        "samsung",
        "android",
        "computer",
        "internet",
    }
)

# Baris papan ketik yang sering dipakai sebagai kata sandi.
_BARIS_KEYBOARD = ("qwertyuiop", "asdfghjkl", "zxcvbnm", "1234567890")

# Penggantian huruf mirip angka/simbol yang umum (p@ssw0rd -> password).
_LEET = str.maketrans({"@": "a", "0": "o", "1": "i", "3": "e", "4": "a",
                       "5": "s", "7": "t", "$": "s", "!": "i"})


def _normalisasi(sandi: str) -> str:
    """Huruf kecil + leet diterjemahkan, untuk pencocokan daftar umum."""
    return sandi.strip().lower().translate(_LEET)


def _dasar(sandi: str) -> str:
    """Bentuk dasar: normalisasi lalu buang angka/simbol di ujung.

    Contoh: "Password123!" -> "password", "bismillah2024" -> "bismillah".
    """
    teks = re.sub(r"[^a-z]+$", "", sandi.strip().lower())
    return teks.translate(_LEET)


def apakah_sandi_umum(sandi: str) -> bool:
    """True bila kata sandi (atau bentuk dasarnya) ada di daftar umum."""
    if not sandi:
        return False
    return _normalisasi(sandi) in SANDI_UMUM or _dasar(sandi) in SANDI_UMUM


def _ada_urutan(teks: str, panjang: int = 5) -> bool:
    """True bila ada urutan naik/turun sepanjang `panjang` (abcde, 54321)."""
    rendah = teks.lower()
    for i in range(len(rendah) - panjang + 1):
        potong = rendah[i:i + panjang]
        if not potong.isalnum():
            continue
        selisih = [ord(b) - ord(a) for a, b in zip(potong, potong[1:])]
        if all(s == 1 for s in selisih) or all(s == -1 for s in selisih):
            return True
    return False


def _ada_keyboard(teks: str, panjang: int = 5) -> bool:
    rendah = teks.lower()
    for baris in _BARIS_KEYBOARD:
        for i in range(len(baris) - panjang + 1):
            potong = baris[i:i + panjang]
            if potong in rendah or potong[::-1] in rendah:
                return True
    return False


def _pola_tanggal(sandi: str) -> bool:
    """8 digit yang membentuk tanggal ddmmyyyy atau yyyymmdd yang masuk akal."""
    if not (len(sandi) == 8 and sandi.isdigit()):
        return False
    for hari, bulan, tahun in (
        (int(sandi[0:2]), int(sandi[2:4]), int(sandi[4:8])),
        (int(sandi[6:8]), int(sandi[4:6]), int(sandi[0:4])),
    ):
        if 1 <= hari <= 31 and 1 <= bulan <= 12 and 1900 <= tahun <= 2099:
            return True
    return False


def deteksi_pola_umum(sandi: str) -> list:
    """Daftar pola umum yang terdeteksi, kosong bila tidak ada.

    Label yang mungkin: "kata sandi umum", "urutan berurutan",
    "baris papan ketik", "karakter berulang", "pola berulang",
    "mirip tanggal". Semua dicek lokal/offline.
    """
    if not sandi:
        return []
    pola = []
    if apakah_sandi_umum(sandi):
        pola.append("kata sandi umum")
    if _ada_urutan(sandi):
        pola.append("urutan berurutan")
    if _ada_keyboard(sandi):
        pola.append("baris papan ketik")
    if len(sandi) >= 4 and len(set(sandi)) == 1:
        pola.append("karakter berulang")
    elif re.fullmatch(r"(.{2,4})\1{2,}", sandi):
        pola.append("pola berulang")
    if _pola_tanggal(sandi):
        pola.append("mirip tanggal")
    return pola


def cek_kekuatan_sandi(sandi: str) -> str:
    if not sandi or len(sandi) < 6:
        return "lemah"

    # Kata sandi umum tetap lemah walau panjang dan campur simbol,
    # karena tebakan pertama penyerang adalah daftar seperti ini.
    if apakah_sandi_umum(sandi):
        return "lemah"

    punya_huruf = any(c.isalpha() for c in sandi)
    punya_angka = any(c.isdigit() for c in sandi)
    punya_simbol = any(not c.isalnum() for c in sandi)

    skor = sum([punya_huruf, punya_angka, punya_simbol])

    if len(sandi) >= 10:
        skor += 1

    if skor <= 1:
        return "lemah"
    elif skor <= 3:
        return "sedang"
    else:
        return "kuat"


def main() -> None:
    print("=== Pemeriksa Keamanan Sosmed ===")
    sandi = input("Masukkan kata sandi yang ingin diperiksa: ")
    hasil = cek_kekuatan_sandi(sandi)
    print(f"Kekuatan kata sandi kamu: {hasil}")
    pola = deteksi_pola_umum(sandi)
    if pola:
        print("Peringatan pola umum terdeteksi: " + ", ".join(pola))
        print("Pola seperti ini paling dulu ditebak penyerang, ganti ya.")
    print()
    print("Tips keamanan akun:")
    print("- Pakai kata sandi berbeda untuk setiap akun")
    print("- Aktifkan verifikasi dua langkah (2FA)")
    print("- Jangan pakai tanggal lahir atau nama sebagai kata sandi")
    print("- Pertimbangkan memakai password manager")


if __name__ == "__main__":
    main()
