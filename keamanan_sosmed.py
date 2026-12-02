"""Pemeriksa keamanan kata sandi media sosial.

Fungsi utama: cek_kekuatan_sandi(sandi) -> "lemah" | "sedang" | "kuat".
Jalankan sebagai program untuk mode interaktif:
    python keamanan_sosmed.py
atau lewat perintah `pemeriksa-keamanan-sosmed` setelah pip install.
"""


def cek_kekuatan_sandi(sandi: str) -> str:
    if not sandi or len(sandi) < 6:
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
    print()
    print("Tips keamanan akun:")
    print("- Pakai kata sandi berbeda untuk setiap akun")
    print("- Aktifkan verifikasi dua langkah (2FA)")
    print("- Jangan pakai tanggal lahir atau nama sebagai kata sandi")
    print("- Pertimbangkan memakai password manager")


if __name__ == "__main__":
    main()
