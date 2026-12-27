# Colab GPU Starter

Template sederhana untuk alur kerja **Antigravity ↔ GitHub ↔ Google Colab (GPU)**.

## Cara Pakai di Google Colab
1. Buka [colab.research.google.com](https://colab.research.google.com) dan upload/buka file `colab_runner.ipynb`.
2. Aktifkan GPU: **Runtime → Change runtime type → T4 GPU** (atau L4/A100) → **Save**.
3. Jalankan cell secara berurutan.
4. Untuk menyimpan model/checkpoint agar tidak hilang saat sesi putus, aktifkan cell **Mount Google Drive**.

## Cara Update Kode
- Edit kode di Antigravity → `git push` ke GitHub.
- Di Google Colab cukup jalankan `!git pull`.
