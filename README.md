# Sistem Antrian M/M/2

Aplikasi web untuk menghitung parameter sistem antrian M/M/2 menggunakan Flask.

## Instalasi

1. Install dependencies:
```bash
pip install -r requirements.txt
```

## Menjalankan Aplikasi

```bash
python app.py
```

Aplikasi akan berjalan di: http://localhost:5000

## Parameter Input

- **Waktu antar kedatangan**: Waktu rata-rata antara kedatangan pelanggan (menit)
- **Waktu pelayanan**: Waktu rata-rata pelayanan per pelayan (menit)

## Output

Aplikasi akan menghitung:
- Laju Kedatangan (λ)
- Laju Pelayanan (μ)
- Pemanfaatan Pelayan (ρ)
- Probabilitas Sistem Kosong (P₀)
- Jumlah Rata-rata dalam Sistem (L)
- Jumlah Rata-rata dalam Antrian (Lq)
- Waktu Rata-rata dalam Sistem (W)
- Waktu Rata-rata dalam Antrian (Wq)

