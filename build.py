#!/usr/bin/env python3
"""Pembangkit web niceincinerator.id.
Ubah isi di file ini, lalu jalankan:  python3 build.py
Hasil ada di folder site/ (siap diunggah ke GitHub Pages).
Aturan isi & desain: skill nice-web.
"""
import os, json, urllib.parse
from datetime import date

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
DOMAIN = "https://niceincinerator.id"
PER = "Desember 2026"            # tanggal data jumlah unit
UNIT, LOKASI, KARYAWAN = 9, 8, 29

WA1, WA1_TAMPIL = "628129903131", "+62 812-990-3131"
TEL2, TEL2_TAMPIL = "62881022759093", "+62 881-0227-59093"
EMAIL, IG = "info@niceincinerator.id", "incinerator.center"
OFFICE = "Kota Jababeka – Cikarang Baru, Jl. Beruang III Kav. B6 No. 25, Jaya Mukti, Cikarang Pusat, Bekasi"
MAPS_OFFICE = "https://maps.app.goo.gl/uhrLSjRrxG8bhQcx5"   # Cikarang (Google Maps resmi, dari Ferry 23 Des)
MAPS_WORKSHOP = "https://maps.app.goo.gl/shtS2uk8DkbnRAyS7"  # Soreang/Pameungpeuk
WORKSHOP = "Jl. Juntigirang No. 131, Bojongkunci, Kec. Pameungpeuk, Kabupaten Bandung, Jawa Barat 40376"

def wa(pesan="Halo NICE, saya ingin konsultasi pengolahan sampah."):
    return f"https://wa.me/{WA1}?text=" + urllib.parse.quote(pesan)

WA_HITUNG = wa("Halo NICE, saya ingin rekomendasi tipe mesin. Perkiraan sampah kami per hari: ... (ton / truk / gerobak). Lokasi: ...")
WA_COMPRO = wa("Halo NICE, mohon dikirimi Company Profile NICE Hydrothermal Incinerator.")
WA_BUNDEL = wa("Halo NICE, mohon dikirimi Bundel Legalitas NICE Hydrothermal Incinerator (SNI, TKDN, uji emisi, sertifikat merek).")
WA_KUNJUNG = wa("Halo NICE, kami ingin menjadwalkan presentasi / kunjungan ke workshop untuk melihat uji bakar.")

IKON_WA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l1.7-4.6A8.5 8.5 0 1 1 8 19.6L3 21z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1.2-1.4-2-1-1 .8c-1-.4-1.7-1.1-2.1-2.1l.8-1-1-2L9 9.5z"/></svg>'

MENU = [  # (file, label) atau (label, [(file, label), ...]) untuk menu bertingkat
    ("index.html", "Beranda"),
    ("Produk", [("produk.html", "Pilihan tipe"), ("cara-kerja.html", "Cara kerja")]),
    ("Bukti", [("bukti.html", "Uji emisi & legalitas"), ("regulasi.html", "Aturan Menteri LH (P.549)"), ("instalasi.html", "Lokasi terpasang")]),
    ("Solusi", [("pemda.html", "Untuk pemerintah daerah"), ("perusahaan.html", "Untuk perusahaan & kawasan")]),
    ("tentang.html", "Tentang Kami"), ("tanya-jawab.html", "Tanya Jawab"), ("unduh.html", "Unduh"), ("kontak.html", "Kontak"),
]

# Postingan Instagram pilihan (diisi dari bahan Ferry): (link postingan, file foto di assets/img/ig/, keterangan singkat)
INSTAGRAM = [  # (jenis "p" atau "reel", kode postingan)
    ("reel", "DbXplC_v_lp"), ("reel", "DYeValcv0Ap"), ("reel", "DaSDTSyPh_O"),
    ("reel", "Dd-a46iP-7X"), ("p", "DPlHmA9j_ZX"), ("p", "Dc-fmD-j3Bh"),
]
WA_BUNDEL = None  # diisi setelah fungsi wa() ada

def menu_html(file, hp=False):
    out = []
    for a, b in MENU:
        if isinstance(b, list):
            if hp:
                out.append(f'<span style="display:block;padding:14px var(--pad) 4px;font-size:14px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--hijau-tua);border-top:1px solid var(--garis)">{a}</span>')
                out += [f'<a class="sub" href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a>' for h, t in b]
            else:
                aktif = any(h == file for h, _ in b)
                sub = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == file else ""}>{t}</a>' for h, t in b)
                out.append(f'<div><button class="induk{" aktif" if aktif else ""}" type="button" aria-haspopup="true">{a}</button><div class="turun">{sub}</div></div>')
        else:
            out.append(f'<a href="{a}"{" aria-current=\"page\"" if a == file else ""}>{b}</a>')
    return "".join(out)

# ------------------------------------------------------------------ data
# Uji emisi utama: AAS No. AAS.LHP.XII.2026.7787, unit NICE di TPST Catu, Bali, sampling 24 & 28 Nov 2026
EMISI_2026 = [  # parameter, hasil, baku mutu, satuan, persen
    ("Dioksin & furan", "0,034", "0,1", "ng-TEQ/Nm³", 0.034/0.1),
    ("Karbon monoksida (CO)", "124", "625", "mg/Nm³", 124/625),
    ("Oksida nitrogen (NOₓ)", "237", "470", "mg/Nm³", 237/470),
    ("Sulfur dioksida (SO₂)", "<2,6", "210", "mg/Nm³", 2.6/210),
    ("Total partikulat", "52,4", "120", "mg/Nm³", 52.4/120),
    ("Merkuri (Hg)", "0,005", "3", "mg/Nm³", 0.005/3),
    ("Hidrogen fluorida (HF)", "<0,96", "2", "mg/Nm³", 0.96/2),
    ("Hidrogen klorida (HCl)", "<3,6", "10", "mg/Nm³", 3.6/10),
]
KET_2026 = ("Hasil uji emisi unit NICE di TPST Catu, Bali (pengambilan contoh 24 dan 28 November 2026). "
            "Hasil / batas baku mutu P.70/2016 Lampiran I, terkoreksi 11% O₂. "
            "PT Anugrah Analisis Sempurna (anggota Saraswanti Group), Laporan No. AAS.LHP.XII.2026.7787. "
            "Tanda &lt; = di bawah batas ukur alat lab.")
# Uji sebelumnya: BINALAB (terakreditasi KAN), 341/U/BINA/XI/2024, sebelum mesin dipakai
EMISI = [  # parameter, hasil, baku mutu, persen
    ("Sulfur dioksida (SO₂)", "144", "210", 144/210),
    ("Hidrogen fluorida (HF)", "1,25", "2", 1.25/2),
    ("Total partikulat", "49", "120", 49/120),
    ("Oksida nitrogen (NOₓ)", "186", "470", 186/470),
    ("Karbon monoksida (CO)", "227", "625", 227/625),
    ("Hidrogen klorida (HCl)", "<2,2", "10", 2.2/10),
    ("Merkuri (Hg)*", "<0,0085", "3", 0.0085/3),
]
LOKASI_DAFTAR = [
    ("Mabes TNI AU", "Jakarta Timur"),
    ("Kawasan industri", "Cikarang"),
    ("Pengelola TPS", "Tigaraksa, Tangerang"),
    ("Pesantren", "Depok"),
    ("Perumahan", "Bandung"),
    ("Pasar Weleri", "Kendal, Jawa Tengah"),
    ("TPST Carangsari (2 unit)", "Bali"),
    ("TPST Catu", "Bali"),
]
TIPE = [  # tipe, kg/jam, ton per 8 jam, cocok, ukuran
    ("AG-100", "100 kg/jam", "±0,8 ton", "±150 liter", "TPS, lingkungan RW, kantor", "1,3 × 2,9 × 2,8 m"),
    ("AG-300", "300 kg/jam", "±2,4 ton", "±250 liter", "TPS 3R, apartemen, terminal, rest area, stasiun", "1,7 × 3,2 × 3,1 m"),
    ("AG-500", "500 kg/jam", "±4,0 ton", "±400 liter", "TPS 3R, TPST, pasar (sisa kering setelah dipilah), kompleks apartemen", "2,1 × 3,8 × 3,5 m"),
]

# ------------------------------------------------------------------ kerangka
def halaman(file, judul, deskripsi, isi, judul_tab=None):
    url = DOMAIN + ("/" if file == "index.html" else "/" + file)
    jt = judul_tab or f"{judul} · NICE Hydrothermal Incinerator"
    ld = {
        "@context": "https://schema.org", "@type": "Organization",
        "name": "Incinerator Center — NICE Hydrothermal Incinerator",
        "parentOrganization": {"@type": "Organization", "name": "PT Sarana Tunas Niaga"},
        "url": DOMAIN, "logo": DOMAIN + "assets/img/logo-nice.png", "email": EMAIL,
        "telephone": WA1_TAMPIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Jl. Beruang III Kav. B6 No. 25, Jaya Mukti",
                    "addressLocality": "Cikarang Pusat, Bekasi", "addressCountry": "ID"},
        "sameAs": [f"https://instagram.com/{IG}", MAPS_OFFICE, MAPS_WORKSHOP],
    }
    return f"""<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">{'<base href="/">' if file == "404.html" else ""}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{jt}</title>{'<meta name="claude:search" content="Situs resmi NICE Hydrothermal Incinerator: mesin pengolah sisa sampah tanpa BBM buatan Incinerator Center. Berisi pilihan tipe, cara kerja, hasil uji emisi, legalitas, lokasi instalasi, dan kontak WhatsApp. Gaya laporan tahunan korporat, navy dan hijau.">' if file == "index.html" else ""}
<meta name="description" content="{deskripsi}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{jt}">
<meta property="og:description" content="{deskripsi}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/og.jpg">
<meta property="og:locale" content="id_ID">
<meta name="theme-color" content="#0A3566">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="preload" href="assets/fonts/source-sans-3-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/source-sans-3-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/nice.css">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
</head>
<body>
<a class="lewati" href="#isi">Langsung ke isi</a>
<div class="bar"><div class="wrap">
  <span><span class="ket">Telepon / WhatsApp</span>&nbsp; <a href="{wa()}">{WA1_TAMPIL}</a></span>
  <span class="tambahan"><a href="tel:+{TEL2}">{TEL2_TAMPIL}</a></span>
  <span class="kanan tambahan"><a href="mailto:{EMAIL}">{EMAIL}</a></span>
</div></div>
<header class="kepala"><div class="wrap">
  <a class="logo-nice" href="index.html" aria-label="NICE — ke beranda"><img src="assets/img/logo-nice.png" alt="NICE" width="600" height="214"></a>
  <nav class="menu" aria-label="Menu utama">{menu_html(file)}</nav>
  <details class="menu-hp"><summary>Menu</summary><nav aria-label="Menu utama">{menu_html(file, hp=True)}</nav></details>
  <a class="logo-ic" href="tentang.html" aria-label="Incinerator Center"><img src="assets/img/logo-ic.png" alt="Incinerator Center" width="584" height="600"></a>
</div></header>
<main id="isi">
{isi}
</main>
{ajakan() if file not in ("kontak.html", "404.html") else ""}
<footer class="kaki"><div class="wrap">
  <div class="atas">
    <div>
      <h4>NICE Hydrothermal Incinerator</h4>
      <p>Produk Incinerator Center, divisi dari PT Sarana Tunas Niaga. Dirancang, dibuat, dan dipasang oleh tim kami sendiri sejak 2023.</p>
      <div class="logos">
        <img src="assets/img/logo-nice.png" alt="NICE" width="600" height="214" style="height:34px">
        <img src="assets/img/logo-ic.png" alt="Incinerator Center" width="584" height="600">
        <img src="assets/img/logo-stn.png" alt="PT Sarana Tunas Niaga" width="600" height="500">
        <img src="assets/img/logo-telkom.png" alt="Telkom University" width="256" height="313">
      </div>
    </div>
    <div>
      <h4>Hubungi kami</h4>
      <ul>
        <li><a href="{wa()}">WhatsApp {WA1_TAMPIL}</a></li>
        <li><a href="tel:+{TEL2}">Telepon {TEL2_TAMPIL}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="https://instagram.com/{IG}">Instagram @{IG}</a></li>
      </ul>
    </div>
    <div>
      <h4>Alamat</h4>
      <p><b>Office</b><br>{OFFICE}<br><a href="{MAPS_OFFICE}">Lihat di Google Maps</a></p>
      <p><b>Workshop</b><br>{WORKSHOP}<br><a href="{MAPS_WORKSHOP}">Lihat di Google Maps</a></p>
    </div>
  </div>
  <div class="bawah"><span>© {date.today().year} PT Sarana Tunas Niaga · Divisi Incinerator Center</span><span>Harga disampaikan melalui Surat Penawaran Harga resmi.</span></div>
</div></footer>
<a class="wa-hp" href="{wa()}">{IKON_WA} WhatsApp {WA1_TAMPIL}</a>
</body>
</html>
"""

def ajakan():
    return f"""<section class="ajakan"><div class="wrap">
  <div>
    <p class="label" style="color:#9FD49F">Langkah berikutnya</p>
    <h2>Kirim perkiraan sampah Bapak/Ibu.<br>Kami balas dengan rekomendasi.</h2>
    <p class="lead" style="color:#D5DFEC">Cukup tulis jumlah sampah per hari (ton, truk, atau gerobak). Kami kirim rekomendasi tipe yang cocok, lalu Surat Penawaran Harga.</p>
  </div>
  <div>
    <a class="nomor-besar" href="{wa()}">{WA1_TAMPIL}</a>
    <p>WhatsApp resmi NICE</p>
    <div class="aksi"><a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Kirim lewat WhatsApp</a></div>
  </div>
</div></section>"""

def bag(no, label, isi, abu=False, id_=None):
    return f"""<section class="bag{' abu' if abu else ''}"{f' id="{id_}"' if id_ else ''}><div class="wrap">
  <p class="nomor">{f"<small>{no}</small>" if no else ""}{label}</p>
  <div class="isi">{isi}</div>
</div></section>"""

def judul_hal(label, h1, lead=""):
    return f"""<section class="judul-hal"><div class="wrap">
  <p class="nomor" style="position:static">{label}</p>
  <div><h1>{h1}</h1>{f'<p class="lead">{lead}</p>' if lead else ''}</div>
</div></section>"""

# ------------------------------------------------------------------ potongan isi
# Catatan: kalimat web sengaja ditulis ulang, tidak sama persis dengan compro & proposal.
# Fakta & angka tetap mengikuti Project_Materi_Marketing_NICE.md Bagian B.3.

def k_masalah():
    return """<h2>Mengapa sampah sebaiknya selesai di tempat asalnya?</h2>
<ul class="butir">
  <li><b>TPA makin penuh</b><span>Kiriman sampah datang setiap hari, sedangkan lahan TPA tidak bertambah.</span></li>
  <li><b>Biaya angkut terus jalan</b><span>Solar, sopir, dan perawatan truk dibayar setiap kali sampah dibawa keluar.</span></li>
  <li><b>Aturan kini lebih jelas</b><span>Sejak Februari 2026, Menteri Lingkungan Hidup menetapkan syarat alat dan batas emisi incinerator, dan kepala daerah diminta memastikannya.</span></li>
</ul>
<p class="lead" style="margin-top:32px">Jawabannya: sisa sampah diolah di lokasi, dengan mesin yang memenuhi aturan dan tidak menambah biaya bahan bakar.</p>"""

def k_rp0():
    return """<h2>Bahan bakarnya adalah sampah itu sendiri.</h2>
<div class="rp0">
  <div class="besar">Rp0<small>untuk BBM, gas, batu bara</small></div>
  <p style="margin:0" class="lead">Mesin dinyalakan dengan sedikit kayu dan siap membakar dalam ±15 menit. Begitu api stabil, sampah yang masuk menjadi bahan bakarnya.</p>
</div>
<h3>Kebutuhan harian yang perlu disiapkan</h3>
<ul class="perlu">
  <li><img src="assets/img/kayu-pemantik.jpg" alt="Kayu pemantik di ruang bakar saat uji bakar" width="479" height="720" loading="lazy"><b>Kayu ±5–10 kg</b><span>per hari, hanya untuk menyalakan</span></li>
  <li><img src="assets/img/panel-kendali.jpg" alt="Panel kendali mesin NICE" width="480" height="720" loading="lazy"><b>Listrik maks. ±2.000 watt</b><span>daya PLN 2.200 VA sudah cukup</span></li>
  <li><img src="assets/img/air.jpg" alt="Uji bakar di workshop" width="479" height="720" loading="lazy"><b>Air ±150–400 liter / 8 jam</b><span>AG-100 ±150 · AG-300 ±250 · AG-500 ±400; air sumur biasa bisa dipakai</span></li>
  <li><img src="assets/img/operator.jpg" alt="Uji bakar AG-500 di workshop" width="480" height="720" loading="lazy"><b>2–3 operator</b><span>AG-500 tiga orang; AG-300 dan AG-100 dua orang</span></li>
</ul>"""

def k_langkah():
    return """<div class="alur">
<ol class="langkah">
  <li><div><b>Pemanasan.</b> Kayu dibakar untuk memanaskan boiler. Sekitar 15 menit kemudian mesin siap.</div></li>
  <li><div><b>Pengisian.</b> Sisa sampah yang sudah dipilah dimasukkan lewat pintu ruang bakar.</div></li>
  <li><div><b>Pembakaran dua tahap.</b> Ruang pertama membakar sampah. Ruang kedua membakar ulang asapnya pada suhu tinggi.</div></li>
  <li><div><b>Penyaringan.</b> Asap melewati penyaring uap air, lalu dibuang lewat cerobong setinggi 14 meter.</div></li>
  <li><div><b>Pengeluaran abu.</b> Abu jatuh ke wadah di bagian bawah dan dikeluarkan secara berkala.</div></li>
</ol>
<figure class="mesin-gambar" style="margin:0"><img src="assets/img/gambar-mesin-depan.png" alt="Gambar ilustrasi mesin NICE tampak depan dengan cerobong 14 meter" width="278" height="1553" loading="lazy"><figcaption>Gambar ilustrasi, tampak depan</figcaption></figure>
</div>"""

def k_tirai():
    return """<div class="catatan-kotak">
  <img src="assets/img/tirai-udara.jpg" alt="Pintu ruang bakar AG-500 saat uji bakar di workshop" width="496" height="826" loading="lazy">
  <div><h3 style="margin-bottom:8px">Pintu dengan tirai udara</h3><p style="margin:0">Blower di atas pintu meniupkan udara saat pintu dibuka. Hasilnya, panas yang mengarah ke operator dan asap yang keluar dari pintu berkurang.</p><p class="kecil" style="margin:10px 0 0">Foto: uji bakar AG-500 di workshop, sebelum dikirim.</p></div>
</div>"""

def k_grafik(data=None, ket=None):
    if data is None:
        data, ket = EMISI_2026, KET_2026
    if ket is None:
        ket = ("Uji sebelum mesin dipakai. Hasil / batas baku mutu P.70/2016, terkoreksi 11% O₂. Laboratorium BINALAB, terakreditasi KAN, "
               "Laporan No. 341/U/BINA/XI/2024. Tanda &lt; = di bawah batas ukur alat lab. Tanda * = di luar ruang lingkup akreditasi KAN.")
        data = [(n, h, bb, "mg/Nm³", p) for n, h, bb, p in data]
    baris = "".join(
        f'<div class="baris{" sorot" if i == 0 and "Dioksin" in n else ""}"><div class="nama"><b>{n}</b><span class="nilai">{h} / {bb} {u}</span></div>'
        f'<div class="rel" role="img" aria-label="{n}: {h} dari batas {bb} {u}"><i style="width:{max(p*100,0.6):.1f}%"></i></div></div>'
        for i, (n, h, bb, u, p) in enumerate(data))
    return f"""<figure class="grafik">
<div class="batas-ket">Garis tegas = batas baku mutu</div>
{baris}
<figcaption>{ket}</figcaption>
</figure>"""

def k_syarat():
    return """<ul class="centang">
  <li>Bersertifikat SNI 8423</li>
  <li>Dua ruang bakar: ruang pertama minimal 800 °C, ruang kedua 850–1.200 °C dengan waktu tinggal asap minimal 2 detik</li>
  <li>Alat pengendali pencemaran udara: penyaring asap dengan uap air</li>
  <li>Lubang pengambilan contoh uji emisi, lengkap dengan tangga dan platform</li>
  <li>Cerobong setinggi minimal 14 meter</li>
  <li>Tempat abu dasar dan sistem pengeluarannya</li>
</ul>"""

def k_tabel_tipe():
    rows = "".join(f'<tr><th scope="row">{t}<small>{k}</small></th><td class="ton" data-label="Sampah per hari (8 jam)">{ton}</td><td data-label="Air per 8 jam">{air}</td><td data-label="Cocok untuk sampah dari">{c}</td><td data-label="Ukuran bodi (l × p × t)">{u}</td></tr>' for t, k, ton, air, c, u in TIPE)
    return f"""<div class="tabel-wadah"><table>
<thead><tr><th scope="col">Tipe</th><th scope="col">Sampah per hari<br>(1 shift, 8 jam)</th><th scope="col">Air<br>per 8 jam</th><th scope="col">Cocok untuk sampah dari</th><th scope="col">Ukuran bodi tanpa cerobong<br>(l × p × t)</th></tr></thead>
<tbody>{rows}</tbody></table></div>"""

def k_banding():
    S = 58
    tipe = [("AG-100", 2.9, 2.8), ("AG-300", 3.2, 3.1), ("AG-500", 3.8, 3.5)]
    x0, dasar, gap = 110, 260, 1.1 * S
    W = x0 + sum(p * S for _, p, _ in tipe) + gap * 2 + 40
    g = []
    for i in range(int(W // S) + 1):
        g.append(f'<line x1="{i*S+10}" y1="{dasar-4.5*S}" x2="{i*S+10}" y2="{dasar}" stroke="#E3E7EC"/>')
    for j in range(5):
        y = dasar - j * S
        g.append(f'<line x1="10" y1="{y}" x2="{W}" y2="{y}" stroke="#E3E7EC"/>')
    g.append(f'<line x1="0" y1="{dasar}" x2="{W}" y2="{dasar}" stroke="#14233A" stroke-width="2"/>')
    h = 1.7 * S; cx = 55
    g.append(f'<circle cx="{cx}" cy="{dasar-h+11}" r="11" fill="#3E4C5E"/>'
             f'<rect x="{cx-14}" y="{dasar-h+25}" width="28" height="{h*0.45}" rx="6" fill="#3E4C5E"/>'
             f'<rect x="{cx-12}" y="{dasar-h+25+h*0.42}" width="10" height="{h*0.5}" fill="#3E4C5E"/>'
             f'<rect x="{cx+2}" y="{dasar-h+25+h*0.42}" width="10" height="{h*0.5}" fill="#3E4C5E"/>'
             f'<text x="{cx}" y="{dasar+26}" text-anchor="middle" font-size="15" fill="#3E4C5E">Orang 1,7 m</text>')
    x = x0
    for nama, p, t in tipe:
        w, hh = p * S, t * S
        g.append(f'<rect x="{x}" y="{dasar-hh}" width="{w}" height="{hh}" fill="#fff" stroke="#0A3566" stroke-width="3"/>'
                 f'<text x="{x+w/2}" y="{dasar-hh/2-4}" text-anchor="middle" font-size="22" font-weight="700" fill="#0A3566">{nama}</text>'
                 f'<text x="{x+w/2}" y="{dasar-hh/2+20}" text-anchor="middle" font-size="15" fill="#3E4C5E">tinggi {str(t).replace(".", ",")} m</text>'
                 f'<text x="{x+w/2}" y="{dasar+26}" text-anchor="middle" font-size="15" fill="#3E4C5E">panjang {str(p).replace(".", ",")} m</text>')
        x += w + gap
    return f"""<figure class="banding"><svg viewBox="0 0 {W:.0f} {dasar+40}" role="img" aria-label="Perbandingan ukuran AG-100, AG-300, dan AG-500 tampak samping dengan orang setinggi 1,7 meter" font-family="Source Sans 3, Arial, sans-serif">{''.join(g)}</svg>
<figcaption>Tampak samping dengan skala yang sama, tanpa cerobong. Satu kotak = 1 × 1 meter. Cerobong semua tipe setinggi 14 meter.</figcaption></figure>"""

def k_lokasi(foto=True):
    li = "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in LOKASI_DAFTAR)
    deret = """<div class="foto-deret lima">
  <figure><img src="assets/img/lokasi-kendal.jpg" alt="Mesin insinerator NICE AG-500 terpasang di Pasar Weleri, Kabupaten Kendal" width="640" height="960" loading="lazy"><figcaption>Terbaru: Pasar Weleri, Kendal</figcaption></figure>
  <figure><img src="assets/img/lokasi-tangerang.jpg" alt="Unit NICE di lokasi pengelola TPS, Tangerang" width="487" height="731" loading="lazy"><figcaption>Pengelola TPS, Tangerang</figcaption></figure>
  <figure><img src="assets/img/lokasi-cikarang.jpg" alt="Unit NICE di kawasan industri, Cikarang" width="480" height="721" loading="lazy"><figcaption>Kawasan industri, Cikarang</figcaption></figure>
  <figure><img src="assets/img/lokasi-depok.jpg" alt="Unit NICE di pesantren, Depok" width="487" height="731" loading="lazy"><figcaption>Pesantren, Depok</figcaption></figure>
  <figure><img src="assets/img/lokasi-carangsari.jpg" alt="Unit NICE di TPST Carangsari, Bali" width="487" height="731" loading="lazy"><figcaption>TPST Carangsari, Bali</figcaption></figure>
</div>""" if foto else ""
    return f"""<div class="lokasi">
  <div><ul class="daftar-lokasi">{li}</ul></div>
  <figure class="peta"><img src="assets/img/peta-instalasi.png" alt="Peta sebaran unit: Jabodetabek 4 unit, Bandung 1 unit, Kendal 1 unit, Bali 3 unit" width="1586" height="486" loading="lazy"><figcaption>Jabodetabek 4 unit · Bandung 1 unit · Kendal 1 unit · Bali 3 unit</figcaption></figure>
</div>{deret}"""

def k_jaminan():
    return """<div class="dua">
<div><h3>Tahapan kerja sama</h3>
<ol class="langkah">
  <li><div>Konsultasi dan survei lokasi</div></li><li><div>Pembuatan mesin di workshop</div></li>
  <li><div>Pengiriman ke lokasi</div></li><li><div>Pemasangan</div></li>
  <li><div>Pelatihan operator</div></li><li><div>Serah terima</div></li><li><div>Layanan purnajual</div></li>
</ol></div>
<div><h3>Yang kami jamin</h3>
<ul class="centang">
  <li>Garansi 1 tahun, termasuk pemeriksaan mesin oleh teknisi kami setiap 6 bulan</li>
  <li>Teknisi merespons dalam 1×24 jam</li>
  <li>Suku cadang tersedia di dalam negeri</li>
  <li>Operator dari pihak Bapak/Ibu kami latih</li>
</ul></div>
</div>"""

FAQ = [
    ("Apakah mesin ini memakai BBM atau gas?",
     "Tidak. Mesin dinyalakan dengan kayu ±5–10 kg per hari dan siap dalam ±15 menit. Setelah api stabil, sampah yang masuk menjadi bahan bakarnya. Kebutuhan lainnya listrik maks. ±2.000 watt (cukup daya PLN 2.200 VA) dan air."),
    ("Sampah apa saja yang bisa diolah?",
     "Sisa sampah rumah tangga dan sejenisnya yang sudah dipilah, sesuai Surat Menteri LH P.549/2026. Limbah B3, kaca, PVC, dan aluminium foil tidak boleh dimasukkan. Sampah basah sebaiknya tidak lebih dari separuh; komposisi yang ideal sekitar 30% basah dan 70% kering."),
    ("Bagaimana dengan asapnya?",
     "Asap dibakar ulang di ruang bakar kedua pada 850–1.200 °C, disaring dengan uap air, lalu dibuang lewat cerobong 14 meter. Uji emisi unit NICE di TPST Catu, Bali (November 2026) menunjukkan 8 parameter yang diuji semuanya di bawah baku mutu P.70/2016."),
    ("Apakah mesin ini menghasilkan dioksin?",
     "Setiap pembakaran sampah berisiko menghasilkan dioksin dan furan, karena itu kadarnya dibatasi aturan. Hasil uji unit NICE di TPST Catu, Bali (November 2026): dioksin dan furan 0,034 ng-TEQ/Nm³, sedangkan batasnya 0,1. Kuncinya ada di pembakaran ulang asap pada suhu tinggi dan pemilahan sampah, terutama memisahkan plastik PVC. Hasil lengkapnya ada di halaman <a href=\"bukti.html\">Uji emisi & legalitas</a>."),
    ("Apakah mesin NICE sesuai aturan pemerintah?",
     "Mesin NICE memenuhi seluruh syarat alat dalam Surat Menteri LH P.549/2026. Selain syarat alat, surat itu juga mengatur kewajiban pengelola, misalnya persetujuan lingkungan dan uji emisi berkala. Penjelasan lengkapnya ada di halaman <a href=\"regulasi.html\">Aturan Menteri LH</a>."),
    ("Berapa orang yang dibutuhkan untuk menjalankannya?",
     "AG-500 minimal 3 orang, AG-300 dan AG-100 minimal 2 orang: satu orang menjalankan mesin, sisanya memasukkan sampah. Operator dari pihak Bapak/Ibu kami latih."),
    ("Tipe mana yang cocok untuk kami?",
     "Tergantung jumlah sampah per hari. Sebagai patokan, AG-100 mengolah ±0,8 ton, AG-300 ±2,4 ton, dan AG-500 ±4,0 ton per shift 8 jam. Kirim perkiraan jumlah truk atau gerobak per hari lewat WhatsApp, kami bantu hitung."),
    ("Bagaimana garansi dan perawatannya?",
     "Garansi 1 tahun dengan pemeriksaan oleh teknisi kami setiap 6 bulan. Teknisi merespons dalam 1×24 jam, dan suku cadangnya tersedia di dalam negeri. Perawatan tetap kami layani setelah garansi berakhir."),
    ("Berapa harganya?",
     "Harga kami sampaikan lewat Surat Penawaran Harga resmi, karena menyesuaikan tipe dan lokasi pemasangan. Kirim perkiraan sampah dan lokasi Bapak/Ibu lewat WhatsApp."),
    ("Bisakah kami melihat mesinnya bekerja?",
     "Bisa. Kami siap memaparkan di kantor Bapak/Ibu, atau menerima kunjungan ke workshop kami di Kabupaten Bandung untuk melihat uji bakar."),
]

def k_tj(jumlah=None):
    daftar = FAQ[:jumlah] if jumlah else FAQ
    return '<div class="tj">' + "".join(f"<details><summary>{q}</summary><div><p>{a}</p></div></details>" for q, a in daftar) + "</div>"

def k_instagram():
    if not INSTAGRAM:
        return ""
    kotak = "".join(
        f'<div class="ig-item"><a class="ig-cadangan" href="https://www.instagram.com/{j}/{k}/">Buka postingan di Instagram →</a>'
        f'<iframe src="https://www.instagram.com/{j}/{k}/embed/" title="Postingan Instagram @{IG}" loading="lazy" scrolling="no"></iframe></div>'
        for j, k in INSTAGRAM)
    return bag("", "Kabar terbaru", f"""<h2>Dari lapangan dan workshop.</h2>
<p class="lead">Pilihan kegiatan terbaru kami dari Instagram @{IG}.</p>
<div class="ig">{kotak}</div>
<p style="margin-top:24px"><a class="panah" href="https://instagram.com/{IG}">Lihat semua di Instagram →</a></p>""")

def k_pita_regulasi():
    return """<section class="pita"><div class="wrap">
  <a href="regulasi.html"><img src="assets/img/p549-hal1.jpg" alt="Halaman pertama Surat Menteri LH P.549/2026" width="509" height="714" loading="lazy"></a>
  <div><p class="label">Aturan terbaru</p><h2>Surat Menteri LH P.549/2026: apa artinya bagi daerah dan perusahaan Bapak/Ibu?</h2><p style="margin:0">Kami rangkum isinya dalam bahasa sederhana, lengkap dengan posisi mesin NICE di setiap syarat.</p></div>
  <div class="aksi" style="margin:0;flex-direction:column;align-items:stretch"><a class="tbl" href="regulasi.html">Baca rangkumannya</a><a class="tbl garis" href="unduh/Surat_Menteri_LH_P549_2026_Insinerator.pdf">Unduh surat (PDF)</a></div>
</div></section>"""

def k_video():
    return bag("", "Video", """<div class="video-blok">
  <div><h2>Lihat mesinnya bekerja.</h2>
  <p class="lead">Unit AG-500 di Bandung: ruang bakar menyala, operator mengaduk sampah, dan cerobong di atasnya.</p>
  <p>Tekan tombol putar. Lamanya 14 detik, tanpa suara.</p></div>
  <figure><video controls muted playsinline preload="none" poster="assets/img/video-ag500.jpg" width="478" height="850" aria-label="Video mesin NICE AG-500 sedang beroperasi"><source src="assets/video/ag500-beroperasi.mp4" type="video/mp4"></video><figcaption>AG-500 beroperasi · perumahan di Bandung</figcaption></figure>
</div>""")

# ------------------------------------------------------------------ halaman
def beranda():
    pembuka = f"""<section class="pembuka"><div class="wrap">
  <div class="teks">
    <p class="label">NICE Hydrothermal Incinerator</p>
    <h1><span>Olah sisa sampah</span><span>di lokasi,</span><span>tanpa BBM.</span></h1>
    <p class="lead">Mesin pengolah sampah buatan Indonesia, kapasitas 100–1.000 kg per jam. Emisinya teruji laboratorium, dan mesinnya sudah bekerja di {LOKASI} lokasi.</p>
    <div class="aksi">
      <a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Konsultasi lewat WhatsApp</a>
      <a class="panah" href="produk.html">Lihat pilihan tipe →</a>
    </div>
    <span class="lencana"><b>Produk</b><i>Dalam Negeri</i></span>
  </div>
  <figure class="foto"><img src="assets/img/hero-ag300-carangsari.jpg" alt="Mesin insinerator NICE AG-300 bermotif ukiran Bali, terpasang di TPST Carangsari, Bali" width="1086" height="1448" fetchpriority="high"><figcaption>AG-300 terpasang · TPST Carangsari, Bali</figcaption></figure>
</div></section>
<section class="bukti-jalur"><div class="wrap"><ul>
  <li><span class="angka">{UNIT} unit</span><span>terpasang di {LOKASI} lokasi, semuanya beroperasi. Terbaru: Pasar Weleri, Kendal ({PER})</span></li>
  <li><span class="angka">0,034</span><span>dioksin & furan, batasnya 0,1. Semua parameter emisi di bawah baku mutu (uji lapangan, Nov 2026)</span></li>
  <li><span class="angka">±63%</span><span>TKDN Kemenperin, tipe 300, 500, dan 1.000</span></li>
  <li><span class="angka">SNI 8423</span><span>bersertifikat, berlaku sampai 2029</span></li>
</ul></div></section>"""

    # --- tampilan laptop: beranda klasik, pendek, pintu ke tiap halaman
    pc = '<div class="pc-only">'
    pc += bag("", "Jelajahi", """<h2>Semua yang perlu Bapak/Ibu ketahui sebelum memutuskan.</h2>
<div class="pintu-foto">
  <a href="produk.html"><img src="assets/img/lokasi-tangerang.jpg" alt="" loading="lazy"><h3>Pilihan tipe</h3><p>AG-100, AG-300, AG-500, dan 1.000 kg per jam sesuai pesanan.</p><span>Selengkapnya</span></a>
  <a href="cara-kerja.html"><img src="assets/img/tirai-udara.jpg" alt="" loading="lazy" style="object-position:50% 40%"><h3>Cara kerja</h3><p>Lima tahap, dua ruang bakar, asap disaring uap air.</p><span>Selengkapnya</span></a>
  <a href="bukti.html"><img src="assets/img/dok-binalab.png" alt="" loading="lazy" style="object-fit:cover;object-position:top"><h3>Uji emisi & legalitas</h3><p>Termasuk dioksin & furan, plus SNI dan TKDN.</p><span>Selengkapnya</span></a>
  <a href="regulasi.html"><img src="assets/img/p549-hal1.jpg" alt="" loading="lazy" style="object-position:top"><h3>Aturan Menteri LH</h3><p>Isi Surat P.549/2026 dalam bahasa sederhana.</p><span>Selengkapnya</span></a>
  <a href="instalasi.html"><img src="assets/img/lokasi-carangsari.jpg" alt="" loading="lazy"><h3>Lokasi terpasang</h3><p>Dari Mabes TNI AU sampai TPST di Bali. Terbaru: Pasar Weleri, Kendal.</p><span>Selengkapnya</span></a>
  <a href="tentang.html"><img src="assets/img/tim-workshop.jpg" alt="" loading="lazy"><h3>Tentang kami</h3><p>Tim, workshop, dan layanan setelah mesin terpasang.</p><span>Selengkapnya</span></a>
</div>""")
    pc += bag("", "Solusi", """<h2>Dua kebutuhan, satu mesin.</h2>
<div class="pintu">
  <a href="pemda.html"><p class="label">Pemerintah daerah</p><h3>Untuk Bupati, Wali Kota, dan DLH →</h3><p>Memenuhi syarat alat dari Menteri LH, buatan dalam negeri ber-TKDN, dan sudah dipakai instansi pemerintah.</p></a>
  <a href="perusahaan.html"><p class="label">Perusahaan & pengelola kawasan</p><h3>Untuk direktur dan pengelola →</h3><p>Sisa sampah selesai di lokasi sendiri, rit truk ke TPA berkurang, tanpa biaya BBM.</p></a>
</div>""", abu=True)
    pc += "</div>"

    # --- tampilan HP: satu halaman panjang
    hp = '<div class="hp-only">'
    hp += bag("01", "Masalah", k_masalah())
    hp += bag("02", "Tanpa BBM", k_rp0() + '<p style="margin-top:32px"><a class="panah" href="cara-kerja.html">Lihat cara kerjanya →</a></p>', abu=True)
    hp += bag("03", "Uji emisi", f"""<h2>Asapnya diuji di lapangan, termasuk dioksin.</h2>
<p class="lead">Contoh asap diambil dari unit NICE yang sedang bekerja di TPST Catu, Bali. Semua parameter di bawah batas.</p>
{k_grafik()}<p style="margin-top:24px"><a class="panah" href="bukti.html">Lihat legalitas lengkap →</a></p>""")
    hp += bag("04", "Lokasi", f"""<h2>Sudah bekerja di {LOKASI} lokasi.</h2>
<p class="lead">{UNIT} unit terpasang, semuanya beroperasi ({PER}). Terbaru: AG-500 di Pasar Weleri, Kendal.</p>{k_lokasi()}""", abu=True)
    hp += bag("05", "Pilih tipe", f"""<h2>Pilih tipe sesuai sampah per hari.</h2>{k_tabel_tipe()}
<p style="margin-top:24px"><a class="panah" href="produk.html">Bandingkan ukuran ketiga tipe →</a></p>""")
    hp += bag("06", "Solusi", """<div class="pintu">
  <a href="pemda.html"><p class="label">Pemerintah daerah</p><h3>Untuk Bupati, Wali Kota, dan DLH →</h3></a>
  <a href="perusahaan.html"><p class="label">Perusahaan & pengelola kawasan</p><h3>Untuk direktur dan pengelola →</h3></a>
</div>""", abu=True)
    hp += "</div>"

    isi = pembuka + k_video() + pc + hp + k_pita_regulasi() + k_instagram()
    isi += bag("", "Tanya jawab", f"""<h2>Pertanyaan yang sering diajukan.</h2>{k_tj(4)}
<p style="margin-top:24px"><a class="panah" href="tanya-jawab.html">Lihat semua pertanyaan →</a></p>""")
    return halaman("index.html", "Beranda",
        "NICE Hydrothermal Incinerator (insinerator) buatan Indonesia: mesin pengolah sisa sampah tanpa BBM, 100–1.000 kg per jam. Uji emisi di bawah baku mutu, TKDN ±63%, SNI 8423. 9 unit terpasang.",
        isi, judul_tab="NICE Hydrothermal Incinerator — Olah sisa sampah di lokasi, tanpa BBM")

def produk():
    isi = judul_hal("Produk", "Tiga tipe siap dibuat, satu lagi sesuai pesanan.",
        "Pilih berdasarkan jumlah sisa sampah per hari. Kapasitas 1.000 kg per jam dibuat sesuai pesanan.")
    isi += bag("01", "Pilihan tipe", f"""{k_tabel_tipe()}
{k_banding()}
<p style="margin-top:28px">Belum tahu jumlah sampahnya? Kirim perkiraan jumlah truk atau gerobak per hari, kami bantu hitung.</p>
<div class="aksi" style="margin-top:12px"><a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Minta rekomendasi tipe</a></div>""")
    isi += bag("02", "Di semua tipe", """<h2>Sama di setiap tipe.</h2>
<ul class="centang">
  <li>Dua ruang bakar dan penyaring asap dengan uap air</li>
  <li>Cerobong 14 meter dengan lubang uji emisi, tangga, dan platform</li>
  <li>Listrik maks. ±2.000 watt, cukup daya PLN 2.200 VA</li>
  <li>Dapat dijalankan hingga 3 shift per hari</li>
  <li>Tirai udara di pintu ruang bakar</li>
  <li>Warna bodi dapat disesuaikan permintaan pembeli</li>
</ul>""", abu=True)
    isi += bag("03", "Kebutuhan harian", k_rp0())
    isi += bag("04", "Harga", f"""<h2>Harga disampaikan lewat Surat Penawaran Harga.</h2>
<p class="lead">Penawaran menyesuaikan tipe dan lokasi pemasangan. Kirim perkiraan sampah dan lokasi Bapak/Ibu, kami balas dengan rekomendasi tipe dan Surat Penawaran Harga resmi.</p>
<div class="aksi"><a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Minta penawaran</a><a class="panah" href="unduh.html">Unduh dokumen →</a></div>""", abu=True)
    return halaman("produk.html", "Produk & pilihan tipe",
        "Pilihan tipe NICE Hydrothermal Incinerator: AG-100, AG-300, AG-500 (±0,8–4 ton per 8 jam), 1.000 kg/jam sesuai pesanan. Ukuran, kebutuhan listrik, air, dan operator.", isi)

def cara_kerja():
    isi = judul_hal("Cara kerja", "Lima tahap dari sampah masuk sampai abu keluar.",
        "Mesin dinyalakan dengan kayu, lalu sampah yang masuk menjadi bahan bakarnya. Asapnya dibakar ulang dan disaring sebelum keluar cerobong.")
    isi += bag("01", "Lima tahap", k_langkah() + k_tirai())
    isi += bag("02", "Tanpa BBM", k_rp0(), abu=True)
    isi += bag("03", "Sampah yang diolah", """<h2>Untuk sisa sampah yang sudah dipilah.</h2>
<p class="lead">Sesuai Surat Menteri LH P.549/2026, incinerator dipakai untuk sisa sampah (residu) setelah dipilah, bukan untuk sisa makanan yang sangat basah. Barang yang masih laku dijual atau bisa didaur ulang sebaiknya dipisahkan lebih dulu.</p>
<ul class="centang">
  <li>Sampah rumah tangga dan sejenisnya yang sudah dipilah</li>
  <li>Tanpa limbah B3, kaca, PVC, dan aluminium foil</li>
</ul>
<p>Ragu apakah sampah Bapak/Ibu cocok? Kirim foto dan perkiraan jumlahnya lewat WhatsApp, kami bantu cek.</p>""")
    return halaman("cara-kerja.html", "Cara kerja",
        "Cara kerja NICE Hydrothermal Incinerator: dua ruang bakar, penyaring asap dengan uap air, cerobong 14 meter, tirai udara di pintu. Tanpa BBM.", isi)

def bukti():
    isi = judul_hal("Uji emisi & legalitas", "Bisa diperiksa, bukan sekadar janji.",
        "Hasil uji laboratorium per parameter (termasuk dioksin dan furan), sertifikat SNI dan TKDN, serta izin usaha. Salinan lengkapnya kami kirim lewat WhatsApp.")
    isi += bag("01", "Uji emisi 2026", f"""<h2>Diuji di lapangan, termasuk dioksin dan furan. Semua di bawah baku mutu.</h2>
<p class="lead">Contoh asap diambil dari unit NICE yang sedang bekerja di TPST Catu, Bali, pada November 2026. Dioksin dan furan, zat yang paling dikhawatirkan dari pembakaran sampah, terukur 0,034 dari batas 0,1.</p>
<div class="emisi">{k_grafik()}
<figure style="margin:0"><a href="assets/img/dok-aas-hasil.jpg"><img src="assets/img/dok-aas-hasil.jpg" alt="Salinan tabel ringkasan hasil uji emisi dari laporan laboratorium AAS" width="959" height="861" loading="lazy" style="border:1px solid var(--garis)"></a><figcaption>Salinan halaman ringkasan hasil dari laporan asli. Klik untuk memperbesar. Laporan lengkap kami kirim lewat WhatsApp.</figcaption></figure></div>
<details class="tj" style="margin-top:40px"><summary>Uji sebelumnya: BINALAB, November 2024</summary><div><p>Uji emisi sebelum mesin dipakai, oleh laboratorium terakreditasi KAN. Tujuh parameter diuji, semuanya di bawah baku mutu.</p>{k_grafik(EMISI)}</div></details>""")
    isi += bag("02", "Syarat alat", f"""<h2>Memenuhi syarat alat dari Menteri Lingkungan Hidup.</h2>
<p class="lead">Surat Menteri LH No. P.549/A/PKL.3-2/02/2026 tanggal 20 Februari 2026 menetapkan syarat incinerator. Mesin NICE memenuhi seluruh syarat alatnya.</p>
{k_syarat()}<p style="margin-top:24px"><a class="panah" href="regulasi.html">Baca rangkuman surat selengkapnya →</a></p>""", abu=True)
    isi += bag("03", "Legalitas", f"""<h2>Dokumen resmi kami.</h2>
<div class="logo-deret" style="margin-bottom:32px"><img src="assets/img/logo-sni.png" alt="SNI" width="600" height="600"><img src="assets/img/logo-tkdn.png" alt="TKDN Kementerian Perindustrian" width="600" height="300" style="height:56px"></div>
<ul class="dok">
  <li><div><b>Nomor Induk Berusaha</b>NIB 1250000610293 · PT Sarana Tunas Niaga</div><img src="assets/img/dok-nib.png" alt="Cuplikan bagian atas NIB" width="1105" height="136" loading="lazy"></li>
  <li><div><b>Sertifikat SNI 8423</b>Untuk seri AG, berlaku sampai 2029</div><img src="assets/img/dok-sni.png" alt="Cuplikan bagian atas sertifikat SNI" width="1041" height="550" loading="lazy"></li>
  <li><div><b>Sertifikat TKDN Kemenperin</b>Tipe 300 (63,65%), tipe 500 (63,01%), tipe 1.000 (63,36%), berlaku sampai 2031</div><img src="assets/img/dok-tkdn.png" alt="Cuplikan bagian atas sertifikat TKDN" width="1041" height="370" loading="lazy"></li>
  <li><div><b>Merek "nice" terdaftar</b>Sertifikat Merek IDM001419577, kelas 11, atas nama PT Sarana Tunas Niaga, berlaku sampai 3 Juli 2035</div><div class="kecil">Sertifikat merek dari Direktorat Jenderal Kekayaan Intelektual</div></li>
  <li><div><b>Uji emisi dan dioksin-furan, November 2026</b>PT Anugrah Analisis Sempurna · Laporan No. AAS.LHP.XII.2026.7787 · unit di TPST Catu, Bali</div><img src="assets/img/dok-aas.png" alt="Cuplikan bagian atas laporan uji AAS" width="981" height="294" loading="lazy"></li>
  <li><div><b>Uji emisi laboratorium terakreditasi KAN, 2024</b>BINALAB · Laporan No. 341/U/BINA/XI/2024</div><img src="assets/img/dok-binalab.png" alt="Cuplikan bagian atas laporan hasil uji emisi" width="1041" height="430" loading="lazy"></li>
</ul>
<p style="margin-top:24px">Salinan lengkap dokumen kami kirim dalam satu bundel PDF, langsung lewat WhatsApp.</p><div class="aksi" style="margin-top:8px"><a class="tbl wa" href="{WA_BUNDEL}">{IKON_WA} Minta Bundel Legalitas</a><a class="panah" href="unduh.html">Dokumen lain →</a></div>""")
    return halaman("bukti.html", "Uji emisi & legalitas",
        "Uji emisi NICE di lapangan (Nov 2026): 8 parameter termasuk dioksin & furan di bawah baku mutu P.70/2016. Memenuhi syarat alat insinerator dalam Surat Menteri LH P.549/2026. SNI 8423, TKDN ±63%.", isi)

REGULASI = [  # butir surat, ringkasan, siapa (mesin/pengelola), posisi NICE
    ("Butir 1", "Pengolahan sampah secara termal mencakup incinerator, gasifikasi, dan pirolisis.", "", "NICE termasuk incinerator."),
    ("Butir 2a", "Minimal 2 ruang bakar.", "mesin", "Terpenuhi: 2 ruang bakar."),
    ("Butir 2b", "Ruang bakar 1 minimal 800 °C; ruang bakar 2 850–1.200 °C, waktu tinggal asap minimal 2 detik.", "mesin", "Terpenuhi."),
    ("Butir 2c", "Cerobong dilengkapi alat pengendali pencemaran udara (contoh di surat: wet scrubber, cyclone separator, filter bag, atau alat lainnya).", "mesin", "Terpenuhi: penyaring asap dengan uap air."),
    ("Butir 2d", "Lubang pengambilan contoh uji emisi, dengan tangga dan platform berpengaman.", "mesin", "Terpenuhi."),
    ("Butir 2e", "Cerobong minimal 14 m, atau 1,5 kali bangunan tertinggi dalam radius 50 m.", "mesin", "Cerobong 14 m. Bangunan sekitar dicek saat survei."),
    ("Butir 2f", "Tempat abu dasar dan sistem pengeluarannya.", "mesin", "Terpenuhi."),
    ("Butir 2g", "Lokasi incinerator minimal 30 m dari permukiman.", "pengelola", "Kami bantu cek saat survei lokasi."),
    ("Butir 3a", "Hanya untuk sampah rumah tangga dan sejenisnya yang sudah dipilah; tanpa B3, kaca, PVC, dan aluminium foil.", "pengelola", "Operator kami latih memilah."),
    ("Butir 3b", "Emisi wajib memenuhi baku mutu Permen LHK P.70/2016.", "mesin", "Uji lapangan Nov 2026: 8 parameter, termasuk dioksin & furan, di bawah baku mutu."),
    ("Butir 3c–f", "Pengelola wajib memantau emisi. Untuk kapasitas di bawah 1.000 ton/hari: uji manual minimal 6 bulan sekali oleh lab terakreditasi dan teregistrasi KLH (dioksin dan furan 5 tahun sekali), lalu melaporkannya.", "pengelola", "Lubang uji dan platform tersedia. Uji dioksin & furan unit NICE (Nov 2026): 0,034 dari batas 0,1 ng-TEQ/Nm³."),
    ("Butir 4", "Abu dasar dan abu terbang ditangani sesuai Permen LHK P.26/2020.", "pengelola", "Abu tertampung di wadah bawah mesin."),
    ("Butir 5", "Wajib persetujuan lingkungan: UKL-UPL untuk kapasitas di bawah 50 ton/hari, AMDAL untuk 50 ton/hari atau lebih.", "pengelola", "Kapasitas NICE di bawah 50 ton/hari."),
    ("Butir 6", "Badan usaha pengolah sampah wajib memiliki perizinan berusaha KBLI 38211.", "pengelola", "Berlaku untuk badan usaha pengelola."),
    ("Butir 7", "Prioritaskan 3R di hulu dan tengah; incinerator hanya untuk residu, bukan sisa makanan berkadar air tinggi.", "pengelola", "Sejalan dengan anjuran kami: pilah dulu."),
    ("Butir 8", "Kepala daerah memastikan sampah yang dibakar tidak mengandung senyawa klorin (misalnya PVC), karena dapat menghasilkan dioksin, furan, dan HCl yang berbahaya.", "pengelola", "Operator kami latih memilah. Hasil uji unit NICE: dioksin & furan dan HCl di bawah baku mutu."),
    ("Butir 9", "Kepala daerah melakukan pemantauan, pengawasan, dan menindak pelanggaran.", "", "Kewenangan pemerintah daerah."),
]

def lencana_siapa(s):
    return f'<span class="siapa {s}">{s}</span>' if s else "–"

def regulasi():
    rows = "".join(
        f'<tr><th scope="row">{a}</th><td data-label="Isi surat">{r}</td>'
        f'<td data-label="Untuk">{lencana_siapa(s)}</td><td data-label="Posisi NICE">{p}</td></tr>'
        for a, r, s, p in REGULASI)
    isi = judul_hal("Aturan Menteri LH", "Surat Menteri LH P.549/2026, dalam bahasa sederhana.",
        "Pada 20 Februari 2026, Menteri Lingkungan Hidup mengirim surat kepada para Gubernur, Bupati, dan Wali Kota tentang pengolahan sampah secara termal menggunakan incinerator.")
    isi += bag("01", "Intinya", f"""<h2>Incinerator boleh dipakai, asal memenuhi syarat.</h2>
<p class="lead">Surat ini (yang memakai ejaan resmi "insinerator") tidak melarang incinerator berdasarkan ukurannya. Yang diatur adalah syarat alat, batas emisi, jenis sampah yang boleh dibakar, dan kewajiban pengelola.</p>
<ul class="butir">
  <li><b>Syarat alat</b><span>Dua ruang bakar, suhu tertentu, pengendali pencemaran udara, lubang uji emisi, cerobong, dan tempat abu. Ini tanggung jawab pembuat mesin.</span></li>
  <li><b>Kewajiban pengelola</b><span>Lokasi, jenis sampah, uji emisi berkala, penanganan abu, persetujuan lingkungan, dan perizinan usaha. Ini tanggung jawab pemilik atau pengelola mesin.</span></li>
</ul>
<div class="aksi"><a class="tbl" href="unduh/Surat_Menteri_LH_P549_2026_Insinerator.pdf">Unduh surat aslinya (PDF, 0,5 MB)</a></div>""")
    isi += bag("02", "Butir demi butir", f"""<h2>Isi surat dan posisi mesin NICE.</h2>
<div class="tabel-wadah tabel-reg"><table>
<thead><tr><th scope="col">Butir</th><th scope="col">Isi surat (diringkas)</th><th scope="col">Untuk</th><th scope="col">Posisi NICE</th></tr></thead>
<tbody>{rows}</tbody></table></div>
<p class="kecil" style="margin-top:18px">Rangkuman ini dibuat untuk memudahkan. Acuan resmi tetap surat aslinya: Surat Menteri LH / Kepala BPLH No. P.549/A/PKL.3-2/02/2026 tanggal 20 Februari 2026, perihal Pengolahan Sampah Secara Termal Menggunakan Insinerator.</p>""", abu=True)
    isi += bag("03", "Pendampingan", f"""<h2>Kami bantu sejak survei lokasi.</h2>
<p class="lead">Saat survei, tim kami ikut memeriksa hal yang menjadi syarat lokasi, misalnya jarak ke permukiman dan tinggi bangunan di sekitar cerobong. Operator dari pihak Bapak/Ibu kami latih memilah sampah yang boleh dibakar.</p>
<div class="aksi"><a class="tbl wa" href="{WA_KUNJUNG}">{IKON_WA} Jadwalkan presentasi</a></div>""")
    return halaman("regulasi.html", "Aturan Menteri LH P.549/2026",
        "Rangkuman Surat Menteri LH P.549/2026 tentang pengolahan sampah secara termal menggunakan insinerator (incinerator), dan posisi mesin NICE di setiap syarat. Unduh surat aslinya.", isi)

def instalasi():
    isi = judul_hal("Lokasi terpasang", f"{UNIT} unit di {LOKASI} lokasi, semuanya beroperasi.",
        f"Pemakainya beragam: instansi pemerintah, kawasan industri, pengelola TPS, pesantren, perumahan, pasar, dan TPST. Data per {PER}.")
    isi += bag("01", "Sebaran", k_lokasi())
    isi += bag("02", "Terbaru", """<div class="video-blok">
  <div><h2>AG-500 di Pasar Weleri, Kabupaten Kendal.</h2>
  <p class="lead">Terpasang Desember 2026 dan sudah beroperasi, untuk Dinas Perdagangan, Koperasi, dan Usaha Kecil dan Menengah Kabupaten Kendal.</p>
  <p>Kapasitasnya 500 kg per jam. Pintunya sudah dilengkapi tirai udara, supaya panas dan asap yang keluar saat pintu dibuka berkurang.</p>
  <p>Tekan tombol putar untuk melihat unitnya dan penyalaan api di ruang bakar. Lamanya 19 detik, tanpa suara.</p></div>
  <figure><video controls muted playsinline preload="none" poster="assets/img/video-kendal.jpg" width="464" height="832" aria-label="Video mesin NICE AG-500 di Pasar Weleri, Kendal"><source src="assets/video/ag500-kendal.mp4" type="video/mp4"></video><figcaption>AG-500 · Pasar Weleri, Kendal</figcaption></figure>
</div>
<div class="tiga-foto" style="margin-top:40px">
  <figure><img src="assets/img/kendal-pemasangan.jpg" alt="Pemasangan cerobong mesin NICE dengan crane di Pasar Weleri, Kendal" width="720" height="960" loading="lazy" style="aspect-ratio:3/4"><figcaption>Pemasangan cerobong dengan crane</figcaption></figure>
  <figure><img src="assets/img/kendal-lengkap.jpg" alt="Mesin NICE AG-500 lengkap dengan cerobong di Pasar Weleri, Kendal" width="720" height="960" loading="lazy" style="aspect-ratio:3/4"><figcaption>Unit lengkap dengan cerobong</figcaption></figure>
  <figure><img src="assets/img/kendal-panel.jpg" alt="Panel kendali mesin NICE di Pasar Weleri, Kendal" width="720" height="960" loading="lazy" style="aspect-ratio:3/4"><figcaption>Panel kendali</figcaption></figure>
</div>""", abu=True)
    isi += bag("03", "Di lapangan", """<div class="dua">
  <figure style="margin:0"><img src="assets/img/operator-carangsari.jpg" alt="Operator pengelola TPST memasukkan sampah ke ruang bakar mesin NICE di Carangsari, Bali" width="670" height="1248" loading="lazy"><figcaption>Operator pengelola TPST Carangsari, Bali, saat mesin bekerja.</figcaption></figure>
  <div><h2>Dijalankan oleh operator setempat.</h2>
  <p class="lead">Operator dari pengelola lokasi kami latih. Selama garansi 1 tahun, teknisi kami memeriksa mesin setiap 6 bulan.</p>
  <p class="kecil">Klien swasta kami sebut per sektor untuk menjaga kerahasiaan.</p></div>
</div>""")
    return halaman("instalasi.html", "Lokasi terpasang",
        "9 unit NICE Hydrothermal Incinerator terpasang di 8 lokasi: Mabes TNI AU, kawasan industri Cikarang, pengelola TPS Tangerang, pesantren Depok, perumahan Bandung, Pasar Weleri Kendal, TPST di Bali.", isi)

def pemda():
    isi = judul_hal("Untuk pemerintah daerah", "Incinerator yang memenuhi surat Menteri LH dan buatan dalam negeri.",
        "Untuk Bupati, Wali Kota, dan Dinas Lingkungan Hidup.")
    isi += bag("01", "Sesuai aturan", f"""<h2>Syarat alat dalam Surat P.549/2026 terpenuhi.</h2>
<p class="lead">Surat itu meminta kepala daerah memastikan setiap incinerator memenuhi syarat alat dan batas emisi. Berikut posisi mesin NICE.</p>
<div class="emisi">{k_syarat()}{k_grafik()}</div>
<p style="margin-top:24px"><a class="panah" href="regulasi.html">Rangkuman surat butir demi butir →</a></p>""")
    isi += bag("02", "Dalam negeri", """<h2>Dibuat di Indonesia, suku cadang tidak menunggu impor.</h2>
<ul class="butir">
  <li><b>TKDN ±63%</b><span>Sertifikat Kemenperin untuk tipe 300 (63,65%), 500 (63,01%), dan 1.000 (63,36%), berlaku sampai 2031.</span></li>
  <li><b>SNI 8423</b><span>Bersertifikat untuk seri AG, berlaku sampai 2029.</span></li>
  <li><b>Workshop sendiri</b><span>Dirancang, dibuat, dan dipasang oleh tim Incinerator Center. Riset didampingi akademisi Telkom University.</span></li>
</ul>""", abu=True)
    isi += bag("03", "Sudah dipakai", f"""<h2>Dipakai instansi pemerintah dan TPST.</h2>
<p class="lead">Mabes TNI AU di Jakarta Timur, TPST Carangsari dan TPST Catu di Bali, dan yang terbaru Pasar Weleri di Kabupaten Kendal. Seluruhnya {UNIT} unit di {LOKASI} lokasi, semuanya beroperasi ({PER}).</p>
{k_lokasi(foto=False)}""")
    isi += bag("04", "Langkah", f"""<h2>Kami siap memaparkan di kantor Bapak/Ibu.</h2>
<p class="lead">Kirim perkiraan sisa sampah terpilah per hari. Kami kirim rekomendasi tipe dan Surat Penawaran Harga, atau menjadwalkan presentasi dan kunjungan ke workshop untuk melihat uji bakar.</p>
<div class="aksi"><a class="tbl wa" href="{WA_KUNJUNG}">{IKON_WA} Jadwalkan presentasi</a><a class="panah" href="{WA_BUNDEL}">Minta bundel legalitas →</a></div>""", abu=True)
    return halaman("pemda.html", "Untuk pemerintah daerah",
        "Incinerator untuk pemerintah daerah: memenuhi syarat alat Surat Menteri LH P.549/2026, uji emisi di bawah baku mutu, TKDN ±63%, SNI 8423. Dipakai Mabes TNI AU dan TPST di Bali.", isi)

def perusahaan():
    isi = judul_hal("Untuk perusahaan & kawasan", "Sisa sampah selesai di lokasi Bapak/Ibu sendiri.",
        "Untuk kawasan industri, perumahan, pesantren, dan pengelola TPS yang ingin mengurangi angkutan sampah ke TPA.")
    isi += bag("01", "Manfaat", """<h2>Truk keluar lebih jarang, tanpa biaya BBM.</h2>
<ul class="butir">
  <li><b>Rit ke TPA berkurang</b><span>Sisa sampah diolah di tempat, sehingga pengangkutan ke TPA bisa dikurangi beserta biaya solar dan sopirnya.</span></li>
  <li><b>Biaya BBM Rp0</b><span>Kayu hanya untuk menyalakan; selebihnya sampah menjadi bahan bakar. Listrik cukup daya PLN 2.200 VA.</span></li>
  <li><b>Sesuai aturan</b><span>Mesin memenuhi syarat alat dari Menteri LH, dan hasil uji emisinya di bawah baku mutu.</span></li>
  <li><b>Didampingi</b><span>Garansi 1 tahun, pemeriksaan teknisi setiap 6 bulan, respons teknisi 1×24 jam.</span></li>
</ul>""")
    isi += bag("02", "Sudah dipakai", f"""<h2>Bekerja di kawasan industri, perumahan, dan pesantren.</h2>
<p class="lead">{UNIT} unit di {LOKASI} lokasi, semuanya beroperasi ({PER}).</p>
{k_lokasi()}""", abu=True)
    isi += bag("03", "Pilih tipe", f"""<h2>Sesuaikan dengan sampah per hari.</h2>
{k_tabel_tipe()}
<div class="aksi"><a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Minta rekomendasi tipe</a><a class="panah" href="{WA_KUNJUNG}">Jadwalkan kunjungan workshop →</a></div>""")
    return halaman("perusahaan.html", "Untuk perusahaan & kawasan",
        "Incinerator untuk kawasan industri, perumahan, pesantren, dan pengelola TPS: sisa sampah selesai di lokasi, biaya BBM Rp0, uji emisi di bawah baku mutu.", isi)

def tentang():
    isi = judul_hal("Tentang kami", "Dirancang, dibuat, dan dirawat oleh tim yang sama.",
        "Incinerator Center adalah divisi PT Sarana Tunas Niaga yang merancang dan membuat mesin pengolah sampah. NICE Hydrothermal Incinerator kami buat di workshop sendiri sejak 2023.")
    isi += f"""<section class="bukti-jalur"><div class="wrap"><ul>
  <li><span class="angka">2023</span><span>mulai membuat mesin NICE</span></li>
  <li><span class="angka">{UNIT} unit</span><span>terpasang di {LOKASI} lokasi</span></li>
  <li><span class="angka">{KARYAWAN}</span><span>karyawan tetap</span></li>
  <li><span class="angka">±63%</span><span>TKDN Kemenperin</span></li>
</ul></div></section>"""
    isi += bag("01", "Tim", """<figure class="foto-lebar"><img src="assets/img/tim-workshop.jpg" alt="Tim Incinerator Center bekerja di workshop" width="1600" height="1048" loading="lazy"><figcaption>Tim Incinerator Center saat bekerja, Desember 2026.</figcaption></figure>
<div class="dua">
  <div><h2>Satu tim dari gambar kerja sampai perawatan.</h2>
  <p class="lead">29 karyawan tetap merancang, membuat, memasang, dan merawat mesin NICE. Seluruh pembuatan dikerjakan dan diawasi langsung di workshop kami.</p></div>
  <div>
    <div style="display:grid;grid-template-columns:72px 1fr;gap:18px;align-items:center;border-top:1px solid var(--teks);padding-top:20px"><img src="assets/img/logo-telkom.png" alt="Telkom University" width="256" height="313"><p style="margin:0">Riset dan pengembangan didampingi akademisi Telkom University.</p></div>
    <p style="margin-top:20px;border-top:1px solid var(--garis);padding-top:20px">Blower, pompa, dan panel kendali buatan dalam negeri, sehingga suku cadang tidak menunggu impor.</p>
  </div>
</div>
<div class="tiga-foto" style="margin-top:40px">
  <figure><img src="assets/img/pengelasan.jpg" alt="Pengelasan di workshop" width="398" height="683" loading="lazy" style="aspect-ratio:3/4"><figcaption>Pengelasan di workshop</figcaption></figure>
  <figure><img src="assets/img/pasang-cerobong.jpg" alt="Pemasangan cerobong di workshop" width="398" height="684" loading="lazy" style="aspect-ratio:3/4"><figcaption>Pemasangan cerobong</figcaption></figure>
  <figure><img src="assets/img/workshop-gedung.jpg" alt="Gedung workshop Incinerator Center, Kabupaten Bandung" width="1000" height="1233" loading="lazy" style="aspect-ratio:3/4"><figcaption>Workshop Incinerator Center, Kabupaten Bandung</figcaption></figure>
</div>""")
    isi += bag("02", "Layanan", """<h2>Pendampingan berlanjut setelah mesin terpasang.</h2>
<div class="tiga-foto" style="margin-bottom:40px">
  <figure><img src="assets/img/layanan-pembuatan.jpg" alt="Pembuatan di workshop" width="669" height="708" loading="lazy"><figcaption>Pembuatan di workshop</figcaption></figure>
  <figure><img src="assets/img/layanan-pengiriman.jpg" alt="Unit dimuat untuk dikirim" width="669" height="708" loading="lazy"><figcaption>Unit dimuat untuk dikirim</figcaption></figure>
  <figure><img src="assets/img/layanan-pemasangan.jpg" alt="Pemasangan unit di lokasi pengelola TPS, Tangerang" width="669" height="708" loading="lazy"><figcaption>Pemasangan · Pengelola TPS, Tangerang</figcaption></figure>
</div>""" + k_jaminan(), abu=True)
    isi += bag("03", "Merek & badan hukum", """<h2>Siapa kami, secara resmi.</h2>
<ul class="butir">
  <li><b>NICE</b><span>Merek produk: NICE Hydrothermal Incinerator.</span></li>
  <li><b>Incinerator Center</b><span>Divisi yang merancang, meriset, membuat, dan merawat mesin.</span></li>
  <li><b>PT Sarana Tunas Niaga</b><span>Badan hukum yang menaungi Incinerator Center.</span></li>
</ul>""")
    return halaman("tentang.html", "Tentang kami",
        "Incinerator Center, divisi PT Sarana Tunas Niaga: merancang dan membuat NICE Hydrothermal Incinerator sejak 2023. 29 karyawan tetap, workshop sendiri, R&D didampingi akademisi Telkom University.", isi)

def tanya_jawab():
    isi = judul_hal("Tanya jawab", "Pertanyaan yang sering diajukan.",
        "Jawaban singkat untuk pertanyaan yang paling sering muncul saat presentasi. Klik pertanyaan untuk membuka jawabannya.")
    isi += bag("01", "Pertanyaan", k_tj() + f"""<p style="margin-top:32px">Pertanyaan Bapak/Ibu belum terjawab?</p>
<div class="aksi" style="margin-top:8px"><a class="tbl wa" href="{wa('Halo NICE, saya ingin bertanya: ')}">{IKON_WA} Tanya lewat WhatsApp</a></div>""")
    return halaman("tanya-jawab.html", "Tanya jawab",
        "Tanya jawab seputar NICE Hydrothermal Incinerator: BBM, jenis sampah, asap dan emisi, aturan Menteri LH, operator, tipe, garansi, dan harga.", isi)

def unduh():
    isi = judul_hal("Unduh", "Dokumen untuk Bapak/Ibu.",
        "Unduh langsung, atau minta kami kirimkan lewat WhatsApp.")
    isi += bag("01", "Dokumen", f"""<ul class="unduh-daftar">
  <li><img src="assets/img/brosur-hal1.jpg" alt="Sampul brosur NICE Hydrothermal Incinerator" width="513" height="725"><div><h3>Brosur NICE</h3><p>Ringkasan mesin: kebutuhan kayu, listrik, air, dan operator, hasil uji dioksin, serta TKDN. PDF, 4 halaman, 1,8 MB.</p></div><div class="aksi" style="margin:0"><a class="tbl" href="unduh/Brosur_NICE_Hydrothermal_Incinerator.pdf">Unduh</a></div></li>
  <li><img src="assets/img/dok-sni.png" alt="" width="1041" height="550" style="aspect-ratio:3/4;object-fit:cover;object-position:left top"><div><h3>Bundel Legalitas NICE</h3><p>Sertifikat SNI 8423, sertifikat TKDN, laporan uji laboratorium, dan sertifikat merek. Kami kirim langsung lewat WhatsApp dalam format PDF.</p></div><div class="aksi" style="margin:0"><a class="tbl wa" href="{WA_BUNDEL}">{IKON_WA} Minta</a></div></li>
  <li><img src="assets/img/p549-hal1.jpg" alt="" width="509" height="714"><div><h3>Surat Menteri LH P.549/2026</h3><p>Pengolahan sampah secara termal menggunakan incinerator, 20 Februari 2026. PDF, 4 halaman, 0,5 MB. <a href="regulasi.html">Baca rangkumannya</a>.</p></div><div class="aksi" style="margin:0"><a class="tbl" href="unduh/Surat_Menteri_LH_P549_2026_Insinerator.pdf">Unduh</a></div></li>
  <li><img src="assets/img/tim-workshop.jpg" alt="" width="1600" height="1048" style="aspect-ratio:3/4;object-fit:cover"><div><h3>Company Profile</h3><p>Kami kirim langsung lewat WhatsApp dalam format PDF.</p></div><div class="aksi" style="margin:0"><a class="tbl wa" href="{WA_COMPRO}">{IKON_WA} Minta</a></div></li>
</ul>""")
    return halaman("unduh.html", "Unduh dokumen",
        "Unduh brosur NICE Hydrothermal Incinerator dan Surat Menteri LH P.549/2026, atau minta Bundel Legalitas (SNI 8423, TKDN, uji emisi) lewat WhatsApp.", isi)

def kontak():
    isi = judul_hal("Kontak", "Kirim perkiraan sampah Bapak/Ibu. Kami balas dengan rekomendasi.")
    isi += bag("01", "Tiga langkah", f"""<ol class="tiga-langkah">
  <li>Kirim perkiraan jumlah sampah per hari (ton, truk, atau gerobak) lewat WhatsApp.</li>
  <li>Kami kirim rekomendasi tipe yang cocok.</li>
  <li>Kami kirim Surat Penawaran Harga.</li>
</ol>
<div class="kontak-blok">
  <div>
    <p class="label">Telepon / WhatsApp</p>
    <a class="nomor-besar" href="{wa()}">{WA1_TAMPIL}</a>
    <a class="nomor-besar" href="tel:+{TEL2}">{TEL2_TAMPIL}</a>
    <p class="kecil" style="margin-top:8px">Tekan nomor untuk langsung menghubungi.</p>
    <div class="aksi"><a class="tbl wa" href="{WA_HITUNG}">{IKON_WA} Kirim lewat WhatsApp</a></div>
    <dl class="alamat">
      <dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
      <dt>Instagram</dt><dd><a href="https://instagram.com/{IG}">@{IG}</a></dd>
    </dl>
  </div>
  <div>
    <dl class="alamat" style="margin-top:-22px">
      <dt>Office</dt><dd>{OFFICE}<br><a class="kecil" href="{MAPS_OFFICE}">Buka di Google Maps</a></dd>
      <dt>Workshop</dt><dd>{WORKSHOP}<br><a class="kecil" href="{MAPS_WORKSHOP}">Buka di Google Maps</a></dd>
    </dl>
    <p style="margin-top:28px;border-top:1px solid var(--garis);padding-top:20px">Ingin melihat langsung? Kami siap memaparkan di kantor Bapak/Ibu, atau menerima kunjungan ke workshop untuk melihat uji bakar.</p>
    <a class="panah" href="{WA_KUNJUNG}">Jadwalkan presentasi atau kunjungan →</a>
  </div>
</div>""")
    return halaman("kontak.html", "Kontak",
        "Hubungi NICE Hydrothermal Incinerator: WhatsApp +62 812-990-3131, info@niceincinerator.id. Office Jababeka Cikarang, workshop Kabupaten Bandung.", isi)

def tidak_ada():
    isi = judul_hal("Halaman tidak ditemukan", "Maaf, halaman ini tidak ada.",
        "Mungkin alamatnya berubah. Silakan kembali ke beranda atau hubungi kami.")
    isi += f'<section class="bag"><div class="wrap"><p></p><div class="aksi" style="margin:0"><a class="tbl" href="index.html">Ke beranda</a><a class="tbl wa" href="{wa()}">{IKON_WA} WhatsApp kami</a></div></div></section>'
    return halaman("404.html", "Halaman tidak ditemukan", "Halaman tidak ditemukan.", isi)

PAGES = {"index.html": beranda, "produk.html": produk, "cara-kerja.html": cara_kerja, "bukti.html": bukti,
         "regulasi.html": regulasi, "instalasi.html": instalasi, "pemda.html": pemda, "perusahaan.html": perusahaan,
         "tentang.html": tentang, "tanya-jawab.html": tanya_jawab, "unduh.html": unduh, "kontak.html": kontak, "404.html": tidak_ada}

if __name__ == "__main__":
    for f, fn in PAGES.items():
        with open(os.path.join(OUT, f), "w", encoding="utf-8") as fh:
            fh.write(fn())
    with open(os.path.join(OUT, "CNAME"), "w") as fh:
        fh.write("niceincinerator.id\n")
    with open(os.path.join(OUT, "robots.txt"), "w") as fh:
        fh.write(f"User-agent: *\nAllow: /\nSitemap: {DOMAIN}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{DOMAIN}/{'' if f == 'index.html' else f}</loc></url>" for f in PAGES if f != "404.html")
    with open(os.path.join(OUT, "sitemap.xml"), "w") as fh:
        fh.write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    # Verifikasi Google Search Console (23 Des 2026) — JANGAN DIHAPUS
    with open(os.path.join(OUT, "googlee4162b4457973855.html"), "w") as fh:
        fh.write("google-site-verification: googlee4162b4457973855.html")
    print("Selesai:", len(PAGES), "halaman di", OUT)
