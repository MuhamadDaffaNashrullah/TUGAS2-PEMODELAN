# Panduan Deployment ke Railway

## File yang Diperlukan (Sudah Dibuat)

✅ `Procfile` - Menentukan command untuk menjalankan aplikasi  
✅ `requirements.txt` - Daftar dependensi Python  
✅ `runtime.txt` - Versi Python (opsional)  
✅ `railway.json` - Konfigurasi Railway (opsional)  
✅ `.gitignore` - File yang diabaikan oleh Git  

## Langkah-langkah Deployment

### 1. Persiapan Repository Git

Jika belum menggunakan Git, inisialisasi repository:

```bash
git init
git add .
git commit -m "Initial commit - Sistem Antrian M/M/2"
```

### 2. Push ke GitHub/GitLab/Bitbucket

```bash
# Buat repository baru di GitHub, lalu:
git remote add origin https://github.com/username/repo-name.git
git branch -M main
git push -u origin main
```

### 3. Deploy ke Railway

#### Opsi A: Melalui Railway Dashboard

1. **Login ke Railway**
   - Kunjungi [railway.app](https://railway.app)
   - Login dengan GitHub/GitLab/Bitbucket

2. **Buat Project Baru**
   - Klik "New Project"
   - Pilih "Deploy from GitHub repo"
   - Pilih repository yang sudah dibuat

3. **Konfigurasi**
   - Railway akan otomatis mendeteksi Python
   - Pastikan root directory adalah folder project
   - Railway akan otomatis menjalankan `Procfile`

4. **Deploy**
   - Railway akan otomatis build dan deploy
   - Tunggu hingga build selesai

5. **Generate Domain**
   - Setelah deploy berhasil, klik "Settings"
   - Di bagian "Domains", klik "Generate Domain"
   - Aplikasi akan tersedia di URL yang diberikan

#### Opsi B: Melalui Railway CLI

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Inisialisasi project
railway init

# Deploy
railway up
```

### 4. Environment Variables (Opsional)

Jika perlu environment variables:
- Buka project di Railway dashboard
- Klik "Variables"
- Tambahkan variable yang diperlukan

### 5. Verifikasi Deployment

- Buka URL yang diberikan Railway
- Test aplikasi dengan input beberapa nilai
- Pastikan semua fitur berfungsi dengan baik

## Troubleshooting

### Build Gagal
- Pastikan `requirements.txt` lengkap
- Periksa versi Python di `runtime.txt`
- Cek log build di Railway dashboard

### Aplikasi Tidak Bisa Diakses
- Pastikan port menggunakan environment variable `PORT`
- Periksa logs di Railway dashboard
- Pastikan `Procfile` benar

### Error 500
- Periksa logs aplikasi di Railway
- Pastikan semua template file ada
- Periksa error handling di `app.py`

## Catatan Penting

- Railway menggunakan `PORT` environment variable secara otomatis
- Aplikasi sudah dikonfigurasi untuk production (debug=False)
- Gunicorn digunakan sebagai WSGI server untuk production
- Pastikan semua file template ada di folder `templates/`

## Support

Jika ada masalah, periksa:
- [Railway Documentation](https://docs.railway.app)
- Logs di Railway dashboard
- Status Railway di [status.railway.app](https://status.railway.app)
