package id.urusanku.tema;
import android.graphics.*;
import java.util.*;
/** Seluruh tampilan: layar utama, laci aplikasi, galeri tema, pratinjau, dan menu. Semua digambar sendiri di satu Canvas. */
public final class Layar {
    static final int RUMAH = 0, LACI = 1, GALERI = 2, LIHAT = 3; static final int DIAM = 0, GESER_X = 1, GESER_Y = 2, ANGKAT = 3, LUPA = 4;
    final Sistem s; final Gambar G; final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG), g = new Paint(Paint.ANTI_ALIAS_FLAG), pb = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG); public final List<Tema> tema; List<Sistem.Apl> apl = new ArrayList<Sistem.Apl>(); final HashMap<String, Sistem.Apl> peta = new HashMap<String, Sistem.Apl>();
    int W, H, atas, bawah, mode; final boolean diRumah; Tema aktif, lihat; List<String> depan = new ArrayList<String>(), dok = new ArrayList<String>(); int kolom = 4; boolean nama = true; float besar = 1f;
    float hal, tujuHal, gulirLaci, gulirGaleri, laju, bukaLaci, tujuLaci, geserLihat; int sentuh = DIAM; float sx, sy, lx, ly; long st, lt; boolean tekanLama; String angkat; boolean angkatDok; float ax, ay; List<String[]> menu; String menuJudul; Sistem.Apl menuApl; float mx, my; String pesan; long pesanSampai; String saring = "Semua"; List<Tema> tampil = new ArrayList<Tema>();
    final LinkedHashMap<String, Bitmap> tembolok = new LinkedHashMap<String, Bitmap>(64, .75f, true); final HashSet<String> antre = new HashSet<String>(); Bitmap latarLihat; String latarNama = ""; boolean latarMuat; int versi;
    static final String[] KELOMPOK = {"Semua", "Terang", "Gelap", "Nusantara", "Alam", "Lucu", "Angkasa", "Islami"};
    public Layar(Sistem s, boolean diRumah) {
        this.s = s; this.diRumah = diRumah; G = new Gambar(s); g.setStyle(Paint.Style.STROKE); g.setStrokeCap(Paint.Cap.ROUND); g.setStrokeJoin(Paint.Join.ROUND); if (Glif.D.isEmpty()) try { Glif.muat(new String(s.aset("glif.txt"), "UTF-8")); } catch (Exception e) { /* tanpa ikon garis */ }
        String isi = ""; try { isi = new String(s.aset("tema.txt"), "UTF-8"); } catch (Exception e) { /* tidak terjadi */ } tema = Tema.urai(isi); aktif = cari(s.baca("tema", tema.get(0).id)); lihat = aktif; setel(); mode = diRumah ? RUMAH : GALERI; saringUlang();
    }
    void setel() { kolom = angka(s.baca("kolom", "4"), 4, 4, 5); nama = !s.baca("nama", "ya").equals("tidak"); besar = angka(s.baca("besar", "100"), 100, 80, 120) / 100f; }
    static int angka(String t, int b, int k, int m) { try { return Math.max(k, Math.min(m, Integer.parseInt(t))); } catch (Exception e) { return b; } }
    Tema cari(String id) { for (Tema t : tema) if (t.id.equals(id)) return t; return tema.get(0); }
    void saringUlang() { tampil = new ArrayList<Tema>(); for (Tema t : tema) if (saring.equals("Semua") || t.kelompok.indexOf(saring) >= 0) tampil.add(t); gulirGaleri = 0; }
    public void ukur(int w, int h, int atas, int bawah) { if (w <= 0 || h <= 0) return; if (w != W) { tembolok.clear(); antre.clear(); versi++; } W = w; H = h; this.atas = atas; this.bawah = bawah; }
    public void muatUlang() {
        apl = s.daftar(); peta.clear(); for (Sistem.Apl a : apl) { peta.put(a.kunci, a); if (a.glif == null) a.glif = Glif.dari(a.paket); } Collections.sort(apl, new Comparator<Sistem.Apl>() { public int compare(Sistem.Apl a, Sistem.Apl b) { return a.nama.compareToIgnoreCase(b.nama); } });
        String d = s.baca("depan", ""), k = s.baca("dok", ""); depan = pecah(d); dok = pecah(k); if (d.length() == 0 && k.length() == 0) susunAwal(); buangHilang(depan); buangHilang(dok); tujuHal = Math.min(tujuHal, halaman() - 1); hal = tujuHal; aktif = cari(s.baca("tema", aktif.id)); setel(); tembolok.clear(); antre.clear(); versi++; s.segarkan();
    }
    void buangHilang(List<String> L) { if (apl.isEmpty()) return; for (Iterator<String> i = L.iterator(); i.hasNext(); ) if (!peta.containsKey(i.next())) i.remove(); }
    static List<String> pecah(String t) { List<String> L = new ArrayList<String>(); for (String x : t.split("\n")) if (x.length() > 0) L.add(x); return L; }
    static String gabung(List<String> L) { StringBuilder b = new StringBuilder(); for (String x : L) b.append(x).append('\n'); return b.toString(); }
    void simpanSusunan() { s.simpan("depan", gabung(depan)); s.simpan("dok", gabung(dok)); }
    static final String[] URUT_DOK = {"telepon", "pesan", "peramban", "kamera"}, POPULER = {"com.whatsapp", "com.instagram", "com.facebook.katana", "com.zhiliaoapp.musically", "com.ss.android.ugc.trill", "org.telegram", "com.shopee", "com.gojek", "com.grabtaxi", "com.tokopedia", "id.dana", "com.facebook.orca", "com.spotify", "com.twitter", "com.lazada"}, URUT = {"galeri", "setelan", "toko", "video", "peta", "jam", "kalender", "berkas", "surat", "musik", "kalkulator", "catatan", "kontak", "cuaca"};
    void susunAwal() {
        depan.clear(); dok.clear(); for (String q : URUT_DOK) { Sistem.Apl a = berglif(q); if (a != null) dok.add(a.kunci); }
        int muat1 = kolom * 3; for (String q : POPULER) for (Sistem.Apl a : apl) if (a.paket.startsWith(q) && depan.size() < muat1 - 6) tambah(a); for (String q : URUT) { Sistem.Apl a = berglif(q); if (a != null && depan.size() < muat1) tambah(a); }
        for (Sistem.Apl a : apl) if (a.glif == null && depan.size() < muat1 + kolom * 3) tambah(a); if (!apl.isEmpty()) simpanSusunan();
    }
    void tambah(Sistem.Apl a) { if (!depan.contains(a.kunci) && !dok.contains(a.kunci) && !a.paket.equals("id.urusanku.tema")) depan.add(a.kunci); }
    Sistem.Apl berglif(String q) { for (Sistem.Apl a : apl) if (q.equals(a.glif)) return a; return null; }
    // ---------- ukuran ----------
    float sel() { return (W - 2 * tepi()) / kolom; } float tepi() { return W * .055f; } float uk() { return Math.min(W * .152f, sel() * .80f) * lihat().ukuran * besar; } Tema lihat() { return mode == LIHAT ? lihat : aktif; }
    float tinggiBaris() { return Math.min((isiBawah() - (atas + H * .30f)) / 3f, W * (nama ? .262f : .225f)); } float isiBawah() { return dokAtas() - W * .075f; } float dokAtas() { return H - bawah - W * .235f; }
    int baris1() { return 3; } int baris2() { return Math.max(4, (int) ((isiBawah() - atas - W * .06f) / tinggiBaris())); } int muat(int h) { return kolom * (h == 0 ? baris1() : baris2()); }
    int halaman() { int n = depan.size() - muat(0), h = 1; while (n > 0) { n -= muat(1); h++; } return h; }
    int awal(int h) { return h == 0 ? 0 : muat(0) + (h - 1) * muat(1); }
    float barisY(int h, int b) { return h == 0 ? isiBawah() - (baris1() - b) * tinggiBaris() : atas + W * .06f + b * tinggiBaris(); }
    // ---------- ikon dan tembolok ----------
    Bitmap ikon(final Tema t, final Sistem.Apl a, final int u) {
        final String k = t.id + "|" + a.kunci + "|" + u; Bitmap b = tembolok.get(k); if (b != null) return b; if (antre.contains(k)) return null; antre.add(k); final int v = versi;
        s.diLatar(new Runnable() { public void run() { Bitmap q = null; try { if (a.glif == null && !a.dimuat) { s.muatIkon(a, u); a.dimuat = true; } q = G.ikon(t, a.kunci, a.glif, a.depan, a.belakang, a.utuh, a.mono, u); } catch (Throwable e) { /* ikon dilewati */ } final Bitmap r = q; s.tunda(new Runnable() { public void run() { if (v != versi) return; antre.remove(k); if (r != null) taruh(k, r); s.segarkan(); } }, 0); } }); return null;
    }
    void taruh(String k, Bitmap b) { tembolok.put(k, b); if (tembolok.size() > 260) { Iterator<String> i = tembolok.keySet().iterator(); for (int n = 0; n < 60 && i.hasNext(); n++) { i.next(); i.remove(); } } }
    void gambarApl(Canvas c, Tema t, Sistem.Apl a, float x, float y, float u, boolean tulis, int w, float lebar) { if (a == null) return; Bitmap b = ikon(t, a, Math.round(u)); if (b != null) c.drawBitmap(b, null, new RectF(x - u / 2, y - u / 2, x + u / 2, y + u / 2), pb); if (tulis) { float q = W * .031f; Typeface f = G.huruf("jakarta"); G.teks(c, G.muat(a.nama, q, f, lebar * .94f), x, y + u / 2 + q * 1.28f, q, w, f, Paint.Align.CENTER, true); } }
    // ---------- gambar ----------
    public void gambar(Canvas c) {
        if (W == 0) return; boolean lagi = animasi(); if (mode == GALERI) galeri(c); else if (mode == LIHAT) pratinjau(c); else { rumah(c, aktif); if (bukaLaci > .002f) laci(c); } if (menu != null) gambarMenu(c); if (pesan != null) { if (s.kini() > pesanSampai) pesan = null; else { gambarPesan(c); s.tunda(segar, 400); } } if (lagi) s.segarkan();
    }
    final Runnable segar = new Runnable() { public void run() { s.segarkan(); } };
    boolean animasi() {
        boolean l = false; if (sentuh != GESER_X && Math.abs(hal - tujuHal) > .002f) { hal += (tujuHal - hal) * .24f; l = true; } else if (sentuh != GESER_X) hal = tujuHal;
        if (sentuh != GESER_Y || mode != RUMAH) { if (Math.abs(bukaLaci - tujuLaci) > .004f) { bukaLaci += (tujuLaci - bukaLaci) * .26f; l = true; } else bukaLaci = tujuLaci; }
        if (sentuh == DIAM && Math.abs(laju) > .4f) { if (mode == GALERI) gulirGaleri += laju; else gulirLaci += laju; laju *= .955f; l = true; } else if (sentuh == DIAM) laju = 0; gulirGaleri = Math.max(0, Math.min(gulirGaleri, maksGaleri())); gulirLaci = Math.max(0, Math.min(gulirLaci, maksLaci()));
        if (sentuh != GESER_X && Math.abs(geserLihat) > 1) { geserLihat *= .74f; l = true; } else if (sentuh != GESER_X) geserLihat = 0; return l;
    }
    void rumah(Canvas c, Tema t) {
        float al = 1 - Math.min(1, bukaLaci * 1.6f); if (al <= 0) return; int L = al < 1 ? 1 : 0; if (L == 1) { c.saveLayerAlpha(new RectF(0, 0, W, H), Math.round(al * 255)); } int n = halaman();
        for (int h = (int) Math.floor(hal); h <= Math.ceil(hal); h++) { if (h < 0 || h >= n) continue; c.save(); c.translate((h - hal) * W, 0); if (h == 0) G.jam(c, t, s.kini(), s.baterai(), tepi() * 1.35f, atas + H * .030f, W - tepi() * 1.35f, atas + H * .30f); int a = awal(h), m = muat(h); for (int i = 0; i < m && a + i < depan.size(); i++) { String k = depan.get(a + i); if (k.equals(angkat) && !angkatDok) continue; float[] q = tempat(h, i); gambarApl(c, t, peta.get(k), q[0], q[1], uk(), nama, t.teks, sel()); } c.restore(); }
        dokDanTitik(c, t, n, hal); if (angkat != null && sentuh == ANGKAT) gambarApl(c, t, peta.get(angkat), ax, ay - uk() * .3f, uk() * 1.18f, false, 0, 0); if (L == 1) c.restore();
    }
    float[] tempat(int h, int i) { return new float[]{tepi() + sel() * (i % kolom + .5f), barisY(h, i / kolom) + tinggiBaris() * .42f}; }
    float[] tempatDok(int i) { int n = Math.max(1, dok.size()); float w = W - 2 * tepi(); return new float[]{tepi() + w * (i + .5f) / n, dokAtas() + W * .10f}; }
    void dokDanTitik(Canvas c, Tema t, int n, float h) {
        G.dok(c, t, tepi() * .8f, dokAtas(), W - tepi() * .8f, dokAtas() + W * .20f); for (int i = 0; i < dok.size(); i++) if (!(angkatDok && dok.get(i).equals(angkat))) { float[] q = tempatDok(i); gambarApl(c, t, peta.get(dok.get(i)), q[0], q[1], uk(), false, 0, 0); }
        if (n > 1) for (int i = 0; i < n; i++) { float d = Math.max(0, 1 - Math.abs(i - h)), r = W * .0075f, x = W / 2f + (i - (n - 1) / 2f) * W * .036f, y = dokAtas() - W * .036f; p.setColor(Warna.alfa(t.teks, .38f + .62f * d)); c.drawCircle(x, y, r * (1 + .35f * d), p); }
    }
    // laci: semua aplikasi
    float lacIsi() { return atas + W * .30f; } float barisLaci() { return W * .262f; } float maksLaci() { return Math.max(0, (float) Math.ceil(apl.size() / (float) kolom) * barisLaci() + W * .1f - (H - bawah - lacIsi())); }
    void laci(Canvas c) {
        float y0 = (1 - bukaLaci) * H * .5f; int d = aktif.terang ? 0xFFF7F6FA : 0xFF0C0D14, w = aktif.terang ? 0xFF15161E : 0xFFFFFFFF; p.setColor(Warna.alfa(d, .94f * Math.min(1, bukaLaci * 1.3f))); c.drawRect(0, 0, W, H, p); c.save(); c.translate(0, y0);
        G.teks(c, "Semua aplikasi", tepi(), atas + W * .155f, W * .068f, w, G.huruf("jakarta-tebal"), Paint.Align.LEFT, false); G.teks(c, apl.size() + "", W - tepi(), atas + W * .155f, W * .04f, Warna.alfa(w, .6f), G.huruf("jakarta"), Paint.Align.RIGHT, false); c.save(); c.clipRect(0, lacIsi() - W * .07f, W, H); float u = uk();
        for (int i = 0; i < apl.size(); i++) { float y = lacIsi() + (i / kolom) * barisLaci() - gulirLaci; if (y < -barisLaci() || y > H) continue; gambarApl(c, aktif, apl.get(i), tepi() + sel() * (i % kolom + .5f), y + barisLaci() * .34f, u, true, w, sel()); } c.restore(); c.restore();
    }
    // galeri tema
    float kartuW() { return (W - 2 * tepi() - W * .04f) / 2; } float kartuH() { return kartuW() * 2.05f; } float galeriIsi() { return atas + W * (saranTinggi() + .43f); } float saranTinggi() { return s.sudahUtama() ? 0 : .30f; } float langkah() { return kartuH() + W * .125f; }
    float maksGaleri() { return Math.max(0, galeriIsi() + (float) Math.ceil(tampil.size() / 2f) * langkah() + W * .12f - (H - bawah)); }
    void galeri(Canvas c) {
        c.drawColor(0xFF0E0F18); float o = -gulirGaleri; Typeface tb = G.huruf("jakarta-tebal"), n = G.huruf("jakarta"); G.teks(c, "Tema HP", tepi(), atas + W * .15f + o, W * .092f, 0xFFFFFFFF, tb, Paint.Align.LEFT, false); Path e = Glif.jalur("setelan", W - tepi() - W * .035f, atas + W * .118f + o, W * .066f); g.setColor(0xFFFFFFFF); g.setStrokeWidth(W * .0055f); c.drawPath(e, g);
        float y = atas + W * .21f + o; if (saranTinggi() > 0) { p.setColor(0xFFFCD102); c.drawPath(Bentuk.bulatSudut(tepi(), y, W - tepi(), y + W * .26f, W * .045f), p); G.teks(c, "Jadikan layar utama", tepi() + W * .05f, y + W * .095f, W * .048f, 0xFF15130A, tb, Paint.Align.LEFT, false); G.teks(c, "Sekali saja, supaya ikon dan jam ikut berganti.", tepi() + W * .05f, y + W * .155f, W * .033f, 0xFF3A3412, n, Paint.Align.LEFT, false); G.teks(c, "Ketuk di sini, pilih Tema HP Urusanku.", tepi() + W * .05f, y + W * .205f, W * .033f, 0xFF3A3412, n, Paint.Align.LEFT, false); y += W * .30f; }
        float x = tepi() - geserKelompok; for (String k : KELOMPOK) { float w = G.lebar(k, W * .037f, n) + W * .07f; boolean a = k.equals(saring); p.setColor(a ? 0xFFFFFFFF : 0xFF23253A); c.drawPath(Bentuk.bulatSudut(x, y, x + w, y + W * .095f, W * .05f), p); G.teks(c, k, x + w / 2, y + W * .061f, W * .037f, a ? 0xFF10111A : 0xFFE6E7F2, n, Paint.Align.CENTER, false); x += w + W * .02f; }
        for (int i = 0; i < tampil.size(); i++) { float ky = galeriIsi() + (i / 2) * langkah() + o; if (ky > H || ky + langkah() < 0) continue; float kx = tepi() + (i % 2) * (kartuW() + W * .04f); kartu(c, tampil.get(i), kx, ky); }
    }
    float geserKelompok;
    void kartu(Canvas c, final Tema t, float x, float y) {
        final int w = Math.round(kartuW()), h = Math.round(kartuH()); final String k = "kartu|" + t.id; Bitmap b = tembolok.get(k); Path f = Bentuk.bulatSudut(x, y, x + w, y + h, W * .05f);
        if (b == null) { p.setColor(0xFF1B1D2E); c.drawPath(f, p); if (!antre.contains(k)) { antre.add(k); final int v = versi; s.diLatar(new Runnable() { public void run() { Bitmap q = null; try { q = mini(t, w, h); } catch (Throwable e) { /* kartu kosong */ } final Bitmap r = q; s.tunda(new Runnable() { public void run() { if (v != versi) return; antre.remove(k); if (r != null) taruh(k, r); s.segarkan(); } }, 0); } }); } }
        else c.drawBitmap(b, x, y, pb); if (t == aktif) { g.setColor(0xFFFCD102); g.setStrokeWidth(W * .010f); c.drawPath(Bentuk.bulatSudut(x, y, x + w, y + h, W * .05f), g); } G.teks(c, G.muat(t.nama, W * .038f, G.huruf("jakarta"), w), x + W * .008f, y + h + W * .058f, W * .038f, 0xFFFFFFFF, G.huruf("jakarta"), Paint.Align.LEFT, false);
    }
    static final String[] CONTOH = {"galeri", "video", "toko", "peta", "jam", "kalender", "musik", "setelan", "surat", "cuaca", "catatan", "berkas"}, CONTOH_DOK = {"telepon", "pesan", "peramban", "kamera"};
    /** Gambar kecil satu tema dengan ikon contoh; juga dipakai untuk gambar di situs. */
    public Bitmap mini(Tema t, int w, int h) {
        Bitmap b = Bitmap.createBitmap(w, h, Bitmap.Config.ARGB_8888); Canvas c = new Canvas(b); Gambar q = new Gambar(s); q.H.putAll(new HashMap<String, Typeface>(G.H)); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG); c.clipPath(Bentuk.bulatSudut(0, 0, w, h, w <= 700 ? w * .105f : 0)); Bitmap l = s.gambar("latar/" + (w > 700 ? "" : "k/") + t.latar + ".webp", w, h); if (l != null) tutupi(c, l, w, h, p);
        float e = w * .055f, sl = (w - 2 * e) / 4, u = Math.min(w * .152f, sl * .8f) * t.ukuran, da = h - w * .29f, tr = w * .235f, by = da - w * .05f - tr * 3; q.jam(c, t, CONTOH_JAM, 82, e * 1.35f, h * .075f, w - e * 1.35f, h * .335f); for (int i = 0; i < 12; i++) ic(c, q, t, CONTOH[i], e + sl * (i % 4 + .5f), by + (i / 4 + .45f) * tr, u, p); q.dok(c, t, e * .8f, da, w - e * .8f, da + w * .2f); for (int i = 0; i < 4; i++) ic(c, q, t, CONTOH_DOK[i], e + sl * (i + .5f), da + w * .1f, u, p); return b;
    }
    public static long CONTOH_JAM = jamContoh();
    static long jamContoh() { Calendar k = Calendar.getInstance(); k.set(2027, 0, 1, 9, 41, 0); return k.getTimeInMillis(); }
    void ic(Canvas c, Gambar q, Tema t, String g, float x, float y, float u, Paint p) { Bitmap b = q.ikon(t, g, g, null, null, null, null, Math.max(8, Math.round(u))); c.drawBitmap(b, x - u / 2, y - u / 2, p); }
    static void tutupi(Canvas c, Bitmap l, int w, int h, Paint p) { float k = Math.max(w / (float) l.getWidth(), h / (float) l.getHeight()), a = l.getWidth() * k, b = l.getHeight() * k; c.drawBitmap(l, null, new RectF((w - a) / 2, (h - b) / 2, (w + a) / 2, (h + b) / 2), p); }
    // pratinjau satu tema dengan aplikasi pemiliknya
    void pratinjau(Canvas c) {
        c.drawColor(0xFF0E0F18); mintaLatar(); c.save(); c.translate(geserLihat, 0); if (latarLihat != null && latarNama.equals(lihat.latar)) tutupi(c, latarLihat, W, H, pb); float sh = hal, st2 = tujuHal; hal = 0; float bl = bukaLaci; bukaLaci = 0; rumah(c, lihat); hal = sh; tujuHal = st2; bukaLaci = bl; c.restore();
        float a = dokAtas() - W * .02f; p.setColor(0xFFFFFFFF); p.setShader(new LinearGradient(0, a - W * .16f, 0, a + W * .06f, 0x000E0F18, 0xF50E0F18, Shader.TileMode.CLAMP)); c.drawRect(0, a - W * .16f, W, H, p); p.setShader(null); Typeface tb = G.huruf("jakarta-tebal"), n = G.huruf("jakarta"); G.teks(c, lihat.nama, tepi(), a + W * .055f, W * .058f, 0xFFFFFFFF, tb, Paint.Align.LEFT, false); G.teks(c, (tampil.indexOf(lihat) + 1) + " dari " + tampil.size(), W - tepi(), a + W * .052f, W * .034f, 0xCCFFFFFF, n, Paint.Align.RIGHT, false);
        p.setColor(0xFFFCD102); c.drawPath(Bentuk.bulatSudut(tepi(), a + W * .09f, W - tepi(), a + W * .225f, W * .04f), p); G.teks(c, lihat == aktif ? "Pakai lagi tema ini" : "Pakai tema ini", W / 2f, a + W * .175f, W * .047f, 0xFF15130A, tb, Paint.Align.CENTER, false); p.setColor(0x66000000); c.drawCircle(tepi() + W * .05f, atas + W * .08f, W * .055f, p); g.setColor(0xFFFFFFFF); g.setStrokeWidth(W * .0065f); c.drawPath(Glif.jalur("kembali", tepi() + W * .05f, atas + W * .08f, W * .06f), g);
    }
    void mintaLatar() { if (latarMuat || latarNama.equals(lihat.latar)) return; latarMuat = true; final String n = lihat.latar; s.diLatar(new Runnable() { public void run() { Bitmap q = null; try { q = s.gambar("latar/" + n + ".webp", W, H); } catch (Throwable e) { /* tanpa latar */ } final Bitmap r = q; s.tunda(new Runnable() { public void run() { latarMuat = false; latarNama = n; latarLihat = r; s.segarkan(); } }, 0); } }); }
    // menu
    void bukaMenu(String judul, Sistem.Apl a, String... isi) { menu = new ArrayList<String[]>(); for (int i = 0; i + 1 < isi.length; i += 2) menu.add(new String[]{isi[i], isi[i + 1]}); menuJudul = judul; menuApl = a; s.segarkan(); }
    float menuY() { return H - bawah - W * .06f - menu.size() * W * .135f - W * .15f; }
    void gambarMenu(Canvas c) { p.setColor(0x88000000); c.drawRect(0, 0, W, H, p); float y = menuY(), e = W * .035f; p.setColor(0xFF1C1E2E); c.drawPath(Bentuk.bulatSudut(e, y, W - e, H - bawah - W * .035f, W * .06f), p); G.teks(c, G.muat(menuJudul, W * .046f, G.huruf("jakarta-tebal"), W * .8f), e + W * .05f, y + W * .098f, W * .046f, 0xFFFFFFFF, G.huruf("jakarta-tebal"), Paint.Align.LEFT, false); for (int i = 0; i < menu.size(); i++) G.teks(c, menu.get(i)[0], e + W * .05f, y + W * .15f + i * W * .135f + W * .08f, W * .042f, 0xFFE8E9F4, G.huruf("jakarta"), Paint.Align.LEFT, false); }
    void kata(String t) { pesan = t; pesanSampai = s.kini() + 3200; s.segarkan(); }
    void gambarPesan(Canvas c) { Typeface n = G.huruf("jakarta"); float u = W * .038f, w = Math.min(W * .92f, G.lebar(pesan, u, n) + W * .09f), y = H - bawah - W * .46f; p.setColor(0xEE10111A); c.drawPath(Bentuk.bulatSudut(W / 2f - w / 2, y, W / 2f + w / 2, y + W * .115f, W * .06f), p); G.teks(c, pesan, W / 2f, y + W * .072f, u, 0xFFFFFFFF, n, Paint.Align.CENTER, false); }
    // ---------- sentuhan ----------
    final Runnable lama = new Runnable() { public void run() { if (sentuh == DIAM && menu == null) { tekanLama = true; tahan(); } } };
    public void turun(float x, float y) { sx = lx = x; sy = ly = y; st = lt = s.kini(); sentuh = DIAM; laju = 0; tekanLama = false; s.batal(lama); s.tunda(lama, 460); }
    public void gerak(float x, float y) {
        float dx = x - sx, dy = y - sy, amb = W * .022f; if (sentuh == DIAM && Math.hypot(dx, dy) > amb) {
            s.batal(lama); if (tekanLama && angkat != null) { sentuh = ANGKAT; menu = null; } else if (menu != null || tekanLama) sentuh = LUPA; else sentuh = Math.abs(dx) > Math.abs(dy) ? GESER_X : GESER_Y; lx = x; ly = y; }
        if (sentuh == LUPA || sentuh == DIAM) return; float gx = x - lx, gy = y - ly; long t = s.kini();
        if (sentuh == ANGKAT) { ax = x; ay = y; if (t - lt > 650 && (x < W * .05f || x > W * .95f)) { int n = halaman(); tujuHal = Math.max(0, Math.min(n - 1, tujuHal + (x < W / 2f ? -1 : 1))); lt = t; } s.segarkan(); return; }
        if (mode == RUMAH && tujuLaci < .5f) { if (sentuh == GESER_X) { hal -= gx / W; hal = Math.max(-.12f, Math.min(halaman() - 1 + .12f, hal)); } else bukaLaci = Math.max(0, Math.min(1, -(y - sy) / (H * .5f))); }
        else if (mode == RUMAH) { if (sentuh == GESER_Y) { if (gulirLaci <= 0 && y - sy > 0) bukaLaci = Math.max(0, 1 - (y - sy) / (H * .7f)); else { gulirLaci -= gy; laju = -gy; } } }
        else if (mode == GALERI) { if (sentuh == GESER_Y) { gulirGaleri -= gy; laju = -gy; } else if (diKelompok(sy)) { float w = 0; for (String k : KELOMPOK) w += G.lebar(k, W * .037f, G.huruf("jakarta")) + W * .09f; geserKelompok = Math.max(0, Math.min(w - W + 2 * tepi(), geserKelompok - gx)); } }
        else if (mode == LIHAT && sentuh == GESER_X) geserLihat = dx; lx = x; ly = y; lt = t; s.segarkan();
    }
    boolean diKelompok(float y) { float a = atas + W * (.19f + saranTinggi()) - gulirGaleri; return y > a && y < a + W * .14f; }
    public void naik(float x, float y) {
        s.batal(lama); int m = sentuh; sentuh = DIAM; float dx = x - sx, dy = y - sy; long d = s.kini() - st;
        if (m == ANGKAT) { taruhIkon(x, y); return; } if (m == LUPA) return; if (m == DIAM) { if (tekanLama) { angkat = null; s.segarkan(); return; } ketuk(x, y); return; }
        if (mode == RUMAH && tujuLaci < .5f) { if (m == GESER_X) { int n = halaman(); int k = Math.round(tujuHal); if (Math.abs(dx) > W * .22f || d < 260 && Math.abs(dx) > W * .06f) k += dx < 0 ? 1 : -1; tujuHal = Math.max(0, Math.min(n - 1, k)); } else if (dy < -H * .10f || dy < -W * .08f && d < 260) { tujuLaci = 1; gulirLaci = 0; } else { tujuLaci = 0; if (dy > H * .07f) s.bukaNotifikasi(); } }
        else if (mode == RUMAH) { if (bukaLaci < .80f || gulirLaci <= 0 && dy > W * .12f && d < 260) tujuLaci = 0; else tujuLaci = 1; }
        else if (mode == LIHAT && m == GESER_X && Math.abs(dx) > W * .16f) { int i = tampil.indexOf(lihat) + (dx < 0 ? 1 : -1); if (i >= 0 && i < tampil.size()) { lihat = tampil.get(i); geserLihat = dx < 0 ? W * .5f : -W * .5f; } }
        s.segarkan();
    }
    public void batalSentuh() { s.batal(lama); sentuh = DIAM; angkat = null; s.segarkan(); }
    String diDepan(float x, float y) { int h = Math.round(hal); int a = awal(h); for (int i = 0; i < muat(h) && a + i < depan.size(); i++) { float[] q = tempat(h, i); if (Math.abs(x - q[0]) < sel() / 2 && y > q[1] - tinggiBaris() * .42f && y < q[1] + tinggiBaris() * .58f) return depan.get(a + i); } return null; }
    String diDok(float x, float y) { if (y < dokAtas() || dok.isEmpty()) return null; int i = (int) ((x - tepi()) / ((W - 2 * tepi()) / dok.size())); return dok.get(Math.max(0, Math.min(dok.size() - 1, i))); }
    Sistem.Apl diLaci(float x, float y) { if (y < lacIsi() - W * .07f) return null; int b = (int) Math.floor((y - lacIsi() + gulirLaci + barisLaci() * .03f) / barisLaci()), k = (int) ((x - tepi()) / sel()); int i = b * kolom + Math.max(0, Math.min(kolom - 1, k)); return b >= 0 && i < apl.size() ? apl.get(i) : null; }
    void tahan() {
        if (mode != RUMAH) return; if (tujuLaci > .5f) { Sistem.Apl a = diLaci(sx, sy); if (a != null) { s.getar(); menuAplikasi(a, false); } return; }
        String k = diDok(sx, sy); angkatDok = k != null; if (k == null) k = diDepan(sx, sy); s.getar(); if (k != null) { angkat = k; ax = sx; ay = sy; menuAplikasi(peta.get(k), true); } else menuKosong();
    }
    void menuAplikasi(Sistem.Apl a, boolean diDepan) { if (a == null) return; if (diDepan) bukaMenu(a.nama, a, "Lepas dari layar depan", "lepas", "Info aplikasi", "info", "Copot pemasangan", "copot"); else bukaMenu(a.nama, a, depan.contains(a.kunci) || dok.contains(a.kunci) ? "Sudah ada di layar depan" : "Taruh di layar depan", "taruh", "Taruh di dok", "kedok", "Info aplikasi", "info", "Copot pemasangan", "copot"); }
    void menuKosong() { bukaMenu("Layar depan", null, "Ganti tema", "tema", "Setelan tampilan", "setelan"); }
    void menuSetelan() { bukaMenu("Setelan tampilan", null, "Kolom ikon: " + kolom, "kolom", "Nama aplikasi: " + (nama ? "tampil" : "disembunyikan"), "nama", "Ukuran ikon: " + Math.round(besar * 100) + "%", "besar", "Susun ulang ikon dari awal", "ulang", s.sudahUtama() ? "Ganti ke layar utama lain" : "Jadikan layar utama", "utama", "Buka urusanku.id", "situs"); }
    void pilih(String k) {
        Sistem.Apl a = menuApl; menu = null; angkat = null; if (k.equals("lepas") && a != null) { depan.remove(a.kunci); dok.remove(a.kunci); simpanSusunan(); } else if (k.equals("info") && a != null) s.info(a); else if (k.equals("copot") && a != null) s.copot(a);
        else if (k.equals("taruh") && a != null) { if (!depan.contains(a.kunci)) { depan.add(a.kunci); simpanSusunan(); } kata("Sudah ditaruh di layar depan"); } else if (k.equals("kedok") && a != null) { if (dok.contains(a.kunci)) kata("Sudah ada di dok"); else if (dok.size() >= 5) kata("Dok penuh, lepas satu dulu"); else { depan.remove(a.kunci); dok.add(a.kunci); simpanSusunan(); kata("Sudah ditaruh di dok"); } }
        else if (k.equals("tema")) { mode = GALERI; gulirGaleri = 0; } else if (k.equals("setelan")) menuSetelan(); else if (k.equals("kolom")) { s.simpan("kolom", kolom == 4 ? "5" : "4"); setel(); tujuHal = hal = 0; menuSetelan(); } else if (k.equals("nama")) { s.simpan("nama", nama ? "tidak" : "ya"); setel(); menuSetelan(); } else if (k.equals("besar")) { int b = Math.round(besar * 100) + 10; s.simpan("besar", "" + (b > 120 ? 80 : b)); setel(); menuSetelan(); } else if (k.equals("ulang")) { susunAwal(); tujuHal = 0; kata("Ikon sudah disusun ulang"); } else if (k.equals("utama")) s.jadikanUtama(); else if (k.equals("situs")) s.bukaSitus(); s.segarkan();
    }
    void taruhIkon(float x, float y) {
        String k = angkat; boolean dd = angkatDok; angkat = null; if (k == null) return; if (y > dokAtas() - W * .02f) { int i = Math.max(0, Math.min(dok.size(), Math.round((x - tepi()) / ((W - 2 * tepi()) / Math.max(1, dok.size())) ))); if (dd) { int q = dok.indexOf(k); dok.remove(k); if (i > q) i--; dok.add(Math.max(0, Math.min(dok.size(), i)), k); } else if (dok.size() < 5) { depan.remove(k); dok.add(i, k); } else kata("Dok penuh, lepas satu dulu"); }
        else { int h = Math.round(hal), kl = Math.max(0, Math.min(kolom - 1, (int) ((x - tepi()) / sel()))), b = (int) ((y - barisY(h, 0)) / tinggiBaris()); b = Math.max(0, Math.min((h == 0 ? baris1() : baris2()) - 1, b)); int i = awal(h) + b * kolom + kl; if (dd) dok.remove(k); else depan.remove(k); depan.add(Math.min(depan.size(), i), k); }
        simpanSusunan(); s.segarkan();
    }
    void ketuk(float x, float y) {
        if (menu != null) { float a = menuY() + W * .15f; int i = (int) Math.floor((y - a) / (W * .135f)); if (y >= a && i < menu.size()) pilih(menu.get(i)[1]); else if (y < menuY()) { menu = null; angkat = null; } s.segarkan(); return; }
        if (mode == RUMAH) { if (tujuLaci > .5f) { Sistem.Apl a = diLaci(x, y); if (a != null) { s.buka(a, x, y); } return; } String k = diDok(x, y); if (k == null) k = diDepan(x, y); if (k != null) { Sistem.Apl a = peta.get(k); if (a != null) s.buka(a, x, y); } else if (Math.round(hal) == 0 && y < atas + H * .27f) s.bukaJam(); return; }
        if (mode == LIHAT) { float a = dokAtas() - W * .02f; if (y > a + W * .08f) pakai(); else if (y < atas + W * .16f && x < W * .22f) kembali(); return; }
        float o = -gulirGaleri; if (y < atas + W * .19f + o && x > W * .80f) { menuSetelan(); return; } if (saranTinggi() > 0 && y > atas + W * .21f + o && y < atas + W * .47f + o) { s.jadikanUtama(); return; }
        if (diKelompok(y)) { float q = tepi() - geserKelompok; for (String k : KELOMPOK) { float w = G.lebar(k, W * .037f, G.huruf("jakarta")) + W * .07f; if (x >= q && x <= q + w) { saring = k; saringUlang(); s.segarkan(); return; } q += w + W * .02f; } return; }
        int b = (int) Math.floor((y - galeriIsi() - o) / langkah()); if (y > galeriIsi() + o && b >= 0) { int i = b * 2 + (x > W / 2f ? 1 : 0); if (i < tampil.size()) { lihat = tampil.get(i); mode = LIHAT; s.segarkan(); } }
    }
    void pakai() { aktif = lihat; s.simpan("tema", aktif.id); s.pasangWallpaper(aktif); if (diRumah) { mode = RUMAH; tujuLaci = bukaLaci = 0; tujuHal = hal = 0; } else if (!s.sudahUtama()) { mode = GALERI; gulirGaleri = 0; kata("Wallpaper dipasang. Tinggal jadikan layar utama."); } else mode = GALERI; s.segarkan(); }
    /** Tombol kembali. true = sudah ditangani. */
    public boolean kembali() { if (menu != null) { menu = null; angkat = null; } else if (mode == LIHAT) mode = GALERI; else if (mode == GALERI && diRumah) mode = RUMAH; else if (mode == RUMAH && tujuLaci > 0) tujuLaci = 0; else return diRumah; s.segarkan(); return true; }
    /** Tombol rumah ditekan saat sudah di layar utama. */
    public void rumahDitekan() { menu = null; angkat = null; if (diRumah) mode = RUMAH; tujuLaci = 0; tujuHal = 0; s.segarkan(); }
    public boolean butuhLatarSistem() { return diRumah && mode == RUMAH; }
}
