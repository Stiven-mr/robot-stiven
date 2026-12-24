# Robot Stiven – PID Controller

Repository praktikum Version Control dan CI/CD untuk Robotika.

Proyek ini mengimplementasikan pengendali PID sederhana menggunakan Python sebagai dasar pengembangan sistem kontrol robot.

## 1. Tujuan Proyek

1. Memahami penggunaan Git dan GitHub.
2. Menerapkan struktur repository monorepo.
3. Mengimplementasikan algoritma PID.
4. Melakukan pengujian otomatis menggunakan unit test.
5. Menerapkan GitHub Actions untuk Continuous Integration.
6. Mengembangkan fitur anti-windup pada PID.

## 2. Teknologi yang Digunakan

- Ubuntu 24.04 LTS
- Git dan GitHub
- Python 3
- unittest
- GitHub Actions

## 3. Struktur Repository

robot-stiven/
- hardware/
- firmware/
  - __init__.py
  - pid_controller.py
- ros2_ws/
  - src/
    - robot_description/
    - robot_control/
    - robot_navigation/
    - robot_perception/
- docker/
- docs/
- .github/workflows/
- tests/
  - test_pid.py
- .gitignore
- .gitattributes
- README.md
- CHANGELOG.md

## 4. Implementasi PID

Program PID terdapat pada `firmware/pid_controller.py`.

Pengendali PID terdiri dari tiga komponen:

- Proportional (P): respons berdasarkan error saat ini.
- Integral (I): akumulasi error terhadap waktu.
- Derivative (D): perubahan error terhadap waktu.

Keluaran PID dibatasi menggunakan parameter `output_limits`.

## 5. Menjalankan Program

Program dapat dijalankan menggunakan Python 3.

Perintah simulasi:

`python3 -c 'from firmware.pid_controller import PIDController; p=PIDController(2,0.5,0.1); print(p.update(10,5,0.1))'`

Contoh penggunaan program juga tersedia pada dokumentasi praktikum.

## 6. Pengujian Otomatis

Unit test tersedia pada `tests/test_pid.py`.

Jalankan pengujian menggunakan perintah:

`python3 -m unittest discover -s tests -v`

Pengujian mencakup:

- Perhitungan proportional.
- Perhitungan integral.
- Perhitungan derivative.
- Pembatasan output.
- Fungsi reset.
- Validasi waktu `dt`.

## 7. Pengembangan Selanjutnya

- Implementasi fitur anti-windup.
- Pengujian otomatis melalui GitHub Actions.
- Pull Request dan code review.
- Pembuatan release versi v0.1.0.

## 8. Identitas Pengembang

Nama: Stiven Rain Heart

Program Studi: Robotics Engineering

GitHub: https://github.com/Stiven-mr

Repository: https://github.com/Stiven-mr/robot-stiven
