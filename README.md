# Praktikum CI/CD Container

> [!NOTE]
> This repository was created as part of an academic assignment for the **Pengembangan dan Operasi** course at **Universitas Mikroskil**. It is intended solely for educational purposes and is not intended for production use.

Repository ini merupakan hasil pengerjaan praktikum **Modul 11 – CI/CD Container** pada mata kuliah **Pengembangan dan Operasi** Universitas Mikroskil.

Praktikum ini bertujuan untuk memahami implementasi **Continuous Integration (CI)**, **Continuous Delivery (CD)**, deployment otomatis, serta mekanisme rollback pada aplikasi berbasis container menggunakan GitHub Actions, Docker Hub, dan Docker/Podman.

---

# Teknologi yang Digunakan

- Python
- Flask
- Gunicorn
- Docker
- GitHub Actions
- Docker Hub
- Trivy
- Pytest
- Windows Task Scheduler (adaptasi Windows)

---

# Tahapan Implementasi

## Level 1 – Continuous Integration

- Unit Test
- Build Container Image
- Smoke Test (`/health`)
- Security Scan menggunakan Trivy
- Simulasi CI gagal dan perbaikan

## Level 2 – Continuous Delivery

- Publish image ke Docker Hub
- Tag `latest`
- Tag SHA Commit
- GitHub Secrets
- Vulnerability Scan

## Level 3 – Continuous Deployment

- Automatic Deployment
- Automatic Update
- Simulasi versi aplikasi rusak
- Quick Rollback
- Permanent Rollback
- Regression Test

---

# Menjalankan Aplikasi

Clone repository:

```bash
git clone https://github.com/vincentlawi/ci-cd-mikroskil-vincentlawi.git

cd ci-cd-mikroskil-vincentlawi
```

Build image:

```bash
docker build -f Containerfile -t myapp .
```

Jalankan container:

```bash
docker run --rm -p 8081:8080 myapp
```

Endpoint:

| Endpoint | Keterangan |
|----------|------------|
| http://localhost:8081/ | Halaman utama |
| http://localhost:8081/health | Health Check |

---

# Status Praktikum

> Status akan diperbarui setelah setiap level berhasil dijalankan dan diverifikasi.

- [ ] Level 1 - Continuous Integration
- [ ] Unit Test
- [ ] Build Container
- [ ] Smoke Test
- [ ] Trivy Security Scan
- [ ] Simulasi CI Gagal
- [ ] Perbaikan CI

- [ ] Level 2 - Continuous Delivery
- [ ] Docker Hub Publish
- [ ] SHA Tag
- [ ] latest Tag
- [ ] Vulnerability Scan

- [ ] Level 3 - Continuous Deployment
- [ ] Automatic Deployment
- [ ] Automatic Update
- [ ] Quick Rollback
- [ ] Permanent Rollback
- [ ] Regression Test

---

# Dokumentasi

Repository GitHub:

https://github.com/vincentlawi/ci-cd-mikroskil-vincentlawi

Dokumentasi screenshot setiap tahapan akan disimpan pada folder **Bukti Pengerjaan**.

---

# Catatan Implementasi

Praktikum ini dikerjakan pada sistem operasi Windows.

Apabila diperbolehkan oleh dosen, deployment diadaptasi menggunakan Docker, Docker Compose, PowerShell, dan Windows Task Scheduler sebagai alternatif implementasi Podman, Quadlet, dan systemd pada Linux.

---

# Atribusi

Starter project yang digunakan pada praktikum ini berasal dari repository berikut:

https://github.com/Yoruxyv/ci-cd-mikroskill

Repository tersebut digunakan sebagai dasar pembelajaran. Seluruh konfigurasi, pengujian, deployment, dokumentasi, serta verifikasi pada repository ini dilakukan menggunakan lingkungan dan akun milik penulis.

---

# Identitas Mahasiswa

- **Nama:** Vincent Lawi
- **NIM:** *(Isi NIM kamu)*
- **Program Studi:** *(Isi program studimu)*
- **Mata Kuliah:** Pengembangan dan Operasi
- **Institusi:** Universitas Mikroskil