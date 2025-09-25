# PMB Chatbot Unismuh Makassar

Aplikasi chatbot penerimaan mahasiswa baru (PMB) Unismuh Makassar berbasis Flask dan Google Vertex AI, dengan UI modern dan responsif.

## Fitur

- Chatbot PMB dengan bubble chat, quick questions, dan loading indicator
- Integrasi Google Vertex AI untuk jawaban cerdas
- Landing page PMB Unismuh Makassar dengan desain modern (Tailwind CSS)
- Floating chatbot icon
- Responsif untuk desktop dan mobile

### Tampilan Awal
![Tampilan Awal](https://res.cloudinary.com/dfauictqz/image/upload/v1758806403/Screenshot_188_dn9lji.png)  
Halaman landing page dengan desain modern untuk penerimaan mahasiswa baru.

### Tampilan Chat
![Tampilan Chat](https://res.cloudinary.com/dfauictqz/image/upload/v1758806400/Screenshot_189_boc0bo.png)  
UI chatbot dengan bubble chat interaktif dan quick questions.

## Struktur Project

```
PMB-CHATBOT/
├── app.py                # Backend Flask
├── requirements.txt      # Daftar dependensi Python
├── templates/
│   ├── index.html        # Landing page PMB
│   └── chatbot.html      # UI chatbot
```

## Instalasi

1. Clone repository:
   ```
   git clone https://github.com/Ahmadfaisal04/pmb-chatbot-unismuh.git
   cd pmb-chatbot-unismuh
   ```
2. Buat dan aktifkan virtual environment (opsional):
   ```
   python -m venv venv
   .\venv\Scripts\activate   # Windows
   source venv/bin/activate   # Mac/Linux
   ```
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Jalankan aplikasi:
   ```
   python app.py
   ```

## Konfigurasi Google Cloud

- Pastikan sudah mengaktifkan Vertex AI dan melakukan autentikasi Google Cloud SDK:
  ```
  gcloud auth application-default login
  ```
- Update endpoint dan project sesuai kebutuhan di `app.py`.

## License

MIT
