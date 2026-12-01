# TEST_REPORT — Pitch a Game in One Line (tester independen, dalam sesi koordinator)

- Bounty: `u-shino-pitch-a-game-in-one-line-a0014c57`
- Repo: `~/workspace/makefun/pitch-a-game/`
- Diuji: 2026-12-02 ~04:27 WIB (in-window; R1 cutoff 12:08 WIB)
- `main.py` diuji apa adanya; satu edit kecil sesudah uji pertama (blok verify-write, pola fortune/monday) lalu uji ulang penuh — hash output TIDAK berubah.

## Baris final yang diuji

> DEAD LETTER OFFICE: sort undelivered mail for the dead — open one letter and a stranger's whole day rewrites itself around your reply.

## 1. Eksekusi independen (2x) — PASS

```sh
ENTRY_OUTPUT=/tmp/pitch-t1/entry.txt python3 main.py   # exit 0
ENTRY_OUTPUT=/tmp/pitch-t2/entry.txt python3 main.py   # exit 0
sha256sum /tmp/pitch-t1/entry.txt /tmp/pitch-t2/entry.txt
cmp /tmp/pitch-t1/entry.txt /tmp/pitch-t2/entry.txt
```

| Pemeriksaan | Hasil |
|---|---|
| sha256 run 1 | `d89591a129d0810e9b6f5b73bc384cbf22e72f511e675e14577a52d1d7379dcb` |
| sha256 run 2 | `d89591a129d0810e9b6f5b73bc384cbf22e72f511e675e14577a52d1d7379dcb` |
| `cmp` | byte-identik (deterministik) |
| mode file | 644 (terbaca semua user) |
| Python | 3.12.3 |

## 2. Gate format — PASS

| Pemeriksaan | Hasil |
|---|---|
| Panjang | 134 karakter (gate 1–140) |
| Satu baris | ya (tanpa newline) |
| Bukan hanya whitespace | ya |
| UTF-8 | ya (satu em-dash U+2014) |
| Network / jam / random / env | tidak ada (string literal; hanya `$ENTRY_OUTPUT` untuk redirect lokal) |

## 3. Kriteria juri (cek statis vs §41 judge-briefs.md) — PASS

- k1: nama game + hook dalam satu baris — ya.
- k2: premis orisinal (kantor surat tak terkirim untuk orang mati) — ya, bukan genre familiar.
- k3: jelas saat pertama dibaca — ya.
- k4: momen bermain konkret ("open one letter... rewrites itself around your reply") — ya.
- k5: tanpa filler/klise/hype ("fun", "amazing", "epic" tidak ada) — ya.

## Cacat

Tidak ada. 0 defect.

## Verdict

**LAYAK SUBMIT.** Lanjut ke gerbang sim-judge.
