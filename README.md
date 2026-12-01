# Template LaTeX Laporan Magang — Politeknik Negeri Banyuwangi

Template LaTeX modular siap pakai untuk menyusun **Laporan Magang** Politeknik Negeri Banyuwangi sesuai ketentuan format, lembar pengesahan, halaman pemisah, dan sistematika bab pada `Template Laporan Magang.docx`.

[![Buka di Overleaf](https://img.shields.io/badge/%E2%8F%B4%20BUKA%20TEMPLATE%20DI%20OVERLEAF-47A141?style=for-the-badge&logo=overleaf&logoColor=white&labelColor=2f6b33)](https://www.overleaf.com/docs?snip_uri=https%3A%2F%2Fgithub.com%2Fnafisfhkr%2FTemplate-Laporan-Magang-Poliwangi%2Farchive%2Frefs%2Fheads%2Fmain.zip)

> **Catatan Overleaf:** Klik tombol di atas untuk langsung mengimpor template ke Overleaf. Pastikan di **Menu → Settings → Compiler** memilih `pdfLaTeX` dan **Main document** disetel ke `laporan.tex`, lalu tekan **Recompile**.

## Struktur Folder

```text
laporan-magang-latex/
├── laporan.tex                  <- Berkas utama untuk dikompilasi
├── a0-identitas.tex             <- Identitas mahasiswa, prodi, perusahaan, pembimbing
├── a7-katapengantar.tex         <- Kata Pengantar
├── a9-pustaka.bib               <- Referensi BibTeX (gaya APA)
├── a10-lampiran.tex             <- Lampiran laporan
├── b1-bab1.tex                  <- BAB I PENDAHULUAN
├── b2-bab2.tex                  <- BAB II GAMBARAN UMUM PERUSAHAAN
├── b3-bab3.tex                  <- BAB III PELAKSANAAN
├── b4-bab4.tex                  <- BAB IV HASIL DAN PEMBAHASAN
├── b5-bab5.tex                  <- BAB V PENUTUP
├── gambar/                      <- Tempat gambar & logo perusahaan
├── kode/                        <- Tempat berkas kode program pendukung
└── untouch/                     <- Pengaturan format terkunci (jangan diubah)
```

## Aturan Format yang Sudah Terkunci (`untouch/`)

- **Kertas & Margin:** A4 (`oneside`), kiri `3 cm`, atas `2 cm`, kanan `2 cm`, bawah `2 cm`.
- **Huruf & Spasi:** Times New Roman `12 pt`, spasi `1,5`, indentasi awal paragraf `1,25 cm`.
- **Judul Bab:** Romawi (`BAB I`–`BAB V`) ukuran `14 pt` tebal rata tengah kapital; sub-bab `12 pt` tebal (`1.1`, `1.2`, dst.).
- **Nomor Halaman:** Kanan bawah; Romawi kecil untuk halaman awal dan Arab mulai `1` pada `BAB I`.
- **Halaman Kosong Pemisah:** Otomatis disisipkan `"(Halaman ini sengaja dikosongkan)"` setelah Sampul Luar, Halaman Judul, Halaman Pengesahan, Kata Pengantar, Daftar Isi, Daftar Gambar, dan Daftar Tabel.

## Cara Menggunakan & Kompilasi

1. Isi seluruh data pada `a0-identitas.tex`.
2. Sesuaikan `a7-katapengantar.tex`.
3. Tulis isi laporan di `b1-bab1.tex` sampai `b5-bab5.tex`.
4. Tambahkan referensi di `a9-pustaka.bib` lalu kutip dengan `\citep{kunci}` atau `\citet{kunci}`.
5. Kompilasi menjadi PDF menggunakan salah satu cara berikut:
   - **Overleaf:** Unggah folder proyek (atau impor dari GitHub), buka **Menu → Settings → Compiler** pilih `pdfLaTeX`, atur **Main document** ke `laporan.tex`, lalu tekan **Recompile**.
   - **VS Code (ekstensi LaTeX Workshop):** Buka `laporan.tex` lalu jalankan **Build LaTeX project** (otomatis menjalankan `pdflatex` dan `bibtex`).
   - **Terminal lokal (MiKTeX / TeX Live):** Jalankan berurutan agar daftar isi dan daftar pustaka terbaca sempurna:
     ```bash
     pdflatex laporan.tex
     bibtex laporan
     pdflatex laporan.tex
     pdflatex laporan.tex
     ```

## Penulisan dengan AI Agent di Lokal (Opsional)

Jika Anda menyusun atau menyunting laporan secara lokal menggunakan bantuan AI agent, disarankan:

1. Membuat berkas `AGENTS.md` secara lokal di root folder proyek agar AI agent memahami aturan penulisan template ini (berkas mana yang boleh diedit seperti `a0-identitas.tex` dan `b1-bab1.tex`–`b5-bab5.tex`, larangan mengubah folder `untouch/`, format sitasi `\citep`/`\citet`, serta konvensi gambar dan tabel). Berkas `AGENTS.md` sudah dimasukkan ke `.gitignore` agar tetap lokal dan tidak ikut terunggah ke GitHub.
2. Menggunakan distribusi LaTeX lokal (**MiKTeX** / **TeX Live** dengan `pdflatex` + `bibtex`) dan ekstensi **LaTeX Workshop** di VS Code agar agent bisa langsung memverifikasi hasil kompilasi PDF dan Anda dapat mempratinjaunya langsung di editor.
