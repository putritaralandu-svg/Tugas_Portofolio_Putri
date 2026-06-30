# Deployment Notes

Project ini sudah disesuaikan untuk deployment Flask.

## File yang ditambahkan
- Procfile
- runtime.txt

## Langkah deploy ke Render
1. Push project ke GitHub.
2. Buka https://render.com.
3. Buat New Web Service.
4. Hubungkan repository GitHub.
5. Pilih root directory project.
6. Gunakan build command: `pip install -r requirements.txt`
7. Gunakan start command: `gunicorn app:create_app() --bind 0.0.0.0:$PORT`
8. Deploy.

## Catatan penting
- Aplikasi menggunakan database eksternal (TiDB/SQL). Pastikan environment variable diset di hosting.
- Jika database tidak tersedia, halaman akan tetap menampilkan data default yang sudah disiapkan.
