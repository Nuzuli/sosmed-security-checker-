import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from keamanan_sosmed import cek_kekuatan_sandi

def test_sandi_kosong():
    assert cek_kekuatan_sandi("") == "lemah"

def test_sandi_pendek():
    assert cek_kekuatan_sandi("12345") == "lemah"

def test_sandi_huruf_saja():
    assert cek_kekuatan_sandi("abcdef") == "lemah"

def test_sandi_huruf_dan_angka():
    assert cek_kekuatan_sandi("abc123") == "sedang"

def test_sandi_lengkap_pendek():
    assert cek_kekuatan_sandi("abc123!") == "sedang"

def test_sandi_lengkap_panjang():
    assert cek_kekuatan_sandi("abc1234567!") == "kuat"

from keamanan_sosmed import apakah_sandi_umum, deteksi_pola_umum

def test_sandi_umum_persis():
    assert apakah_sandi_umum("password")
    assert cek_kekuatan_sandi("password") == "lemah"

def test_sandi_umum_variasi_angka_simbol():
    # Panjang + huruf + angka + simbol, tapi tetap lemah karena umum.
    assert cek_kekuatan_sandi("Password123!") == "lemah"
    assert cek_kekuatan_sandi("bismillah2024!") == "lemah"

def test_sandi_umum_leet():
    assert apakah_sandi_umum("p@ssw0rd")

def test_sandi_kuat_tidak_umum():
    assert not apakah_sandi_umum("KucingTidurDiAtap#42")
    assert cek_kekuatan_sandi("KucingTidurDiAtap#42") == "kuat"

def test_deteksi_urutan_dan_keyboard():
    pola = deteksi_pola_umum("qwerty123")
    assert "kata sandi umum" in pola
    assert "baris papan ketik" in pola
    assert "urutan berurutan" in deteksi_pola_umum("abcde999")

def test_deteksi_berulang():
    assert "karakter berulang" in deteksi_pola_umum("aaaaaa")
    assert "pola berulang" in deteksi_pola_umum("abcabcabc")

def test_deteksi_tanggal():
    assert "mirip tanggal" in deteksi_pola_umum("17081945")
    assert "mirip tanggal" not in deteksi_pola_umum("99999999")

def test_deteksi_bersih_dan_kosong():
    assert deteksi_pola_umum("KucingTidurDiAtap#42") == []
    assert deteksi_pola_umum("") == []
