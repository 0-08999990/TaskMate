## Identitas Mahasiswa
- *Nama:* DANDY AGUNG APRILIANO
- *NIM:* 2371020126
- *Kelas:* 7E

## Tuatan
lnk repostrori gt hub 
https://github.com/0-08999990/TaskMate
link vidio tutorial
https://drive.google.com/file/d/1_obS0a7FU3xwi-VYEfnYeyc3Am2xhHSK/view?usp=drive_link

# TaskMate - Aplikasi Manajemen Tugas

TaskMate adalah aplikasi web sederhana untuk membantu pengguna mengelola tugas sehari-hari.

## Fitur

* Menambahkan tugas
* Mengedit tugas
* Menghapus tugas
* Menandai tugas selesai
* Filter tugas
* Statistik tugas
* Prioritas tugas

## Teknologi

* Python
* Flask
* HTML
* CSS
* JavaScript
* SQLite

## Cara Menjalankan

1. Install Python.
2. Install Flask dengan perintah:

   pip install -r requirements.txt

3. Jalankan aplikasi:

   python app.py

4. Buka browser:

   http://127.0.0.1:5000

## Author

Mahasiswa





\## REST API Testing



TaskMate menyediakan REST API untuk mengelola tugas.



| Method | Endpoint | Fungsi |

|---|---|---|

| GET | /api/tasks | Mengambil semua tugas |

| POST | /api/tasks | Menambahkan tugas |

| PUT | /api/tasks/<id> | Memperbarui tugas |

| PATCH | /api/tasks/<id>/toggle | Mengubah status tugas |

| DELETE | /api/tasks/<id> | Menghapus tugas |



\### Error Handling

\- HTTP 400: Input tidak valid.

\- HTTP 404: Tugas tidak ditemukan.

\- HTTP 500: Simulasi kegagalan database.





\## Docker Setup



Build Docker image:



docker build -t taskmate .



Run Docker container:



docker run -d -p 5000:5000 --name taskmate-container taskmate



Open the application:



http://localhost:5000







