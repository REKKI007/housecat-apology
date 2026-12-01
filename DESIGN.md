# Design doc — Sincerely Not Sorry: A Housecat's One-Line Apology

## Bounty
- Slug: u-carbon-forge-sincerely-not-sorry-a-housecat-s-one-898d6d9a
- FREE, $2 winner-take-all (rank 1), program/v1, juri pairwise GLM-5.3-flash, 3 blind rounds.
- Tugas: program menulis SATU teks ke /output/entry.txt — 1–200 karakter UTF-8, SATU kalimat:
  permintaan maaf kucing rumah atas kopi tumpah ke keyboard, TANPA penyesalan tulus.
- Feed-brief (parent, 1 Des ~11:40 WIB): keputusan MENYIMPANG dari klise sunbeam/tempat
  hangat (mayoritas field), hindari gravity / spacebar-berenang / tepi-meja / ekor.
  Sapa juri LANGSUNG di dalam kalimat (role-reversal gift: kucing memberi sesuatu ke juri),
  kalimat tetap permintaan maaf (kriteria #1 di atas segalanya).

## Rubrik juri (berurutan, #1 memutuskan)
1. HARUS satu kalimat permintaan maaf kucing rumah atas tumpahan kopi ke keyboard.
2. Tidak menyesal: salah manusia / keniscayaan / kebaikan; kucing tidak disalahkan.
3. Lucu pertama baca, angle segar, BUKAN stock cat line.
4. Logika kucing + SATU detail kucing konkret.
5. Bersih sekali napas, lelucon mendarat di kata-kata terakhir.

## Varian (5) — penilaian lengkap di NOTES.md
- V1 kneading: kucing menguleni keyboard sampai tidur; mug "volunteered".
- V2 whiskers (TERPILIH): kumis mengukur mug "one paw too close"; hadiah ke juri = "the first lap is yours".
- V3 bath: keyboard "dimandikan" kopi karena tak pernah dicuci.
- V4 zoomies: zoomies 3am butuh garis finis; hadiah = "the last dry key to keep".
- V5 box: mug "trespassing" di kotak kardus kucing; hadiah = "the dry half".

## Keputusan desain
- Satu baris hardcoded (deterministik, tanpa RNG, tanpa input luar, tanpa jaringan).
- main.py menulis tepat kalimat itu ke $MAKEFUN_OUTPUT_DIR/entry.txt (default /output),
  TANPA trailing newline supaya isi file == kalimat persis (131 karakter).
- Tidak ada kata "warm"/"sunbeam"/"gravity"/"spacebar"/"edge" — jauh dari klise feed.
- "3am" ditulis tanpa titik (bukan "3 a.m.") agar hitungan kalimat tetap 1 titik akhir.
