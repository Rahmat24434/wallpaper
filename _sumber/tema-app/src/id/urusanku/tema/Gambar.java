package id.urusanku.tema;
import android.graphics.*;
import java.util.Calendar;
import java.util.HashMap;
/** Menggambar ikon, jam, dan dok sesuai tema. */
final class Gambar {
    final Sistem s; final Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG), g = new Paint(Paint.ANTI_ALIAS_FLAG); final HashMap<String, Typeface> H = new HashMap<String, Typeface>();
    static final String[] HARI = {"Minggu", "Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"}, BULAN = {"Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"}, KATA = {"dua belas", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan", "sepuluh", "sebelas"};
    Gambar(Sistem s) { this.s = s; g.setStyle(Paint.Style.STROKE); g.setStrokeCap(Paint.Cap.ROUND); g.setStrokeJoin(Paint.Join.ROUND); }
    Typeface huruf(String n) { Typeface t = H.get(n); if (t == null) { t = s.huruf(n); H.put(n, t); } return t; }
    static int acak(String k) { int h = 7; for (int i = 0; i < k.length(); i++) h = h * 31 + k.charAt(i); return (h ^ (h >>> 15)) & 0x7FFFFFFF; }

    /** Ikon jadi (bitmap persegi ukuran u). Dipanggil di latar belakang; tidak memakai p/g bersama. */
    Bitmap ikon(Tema t, String kunci, String glif, Bitmap depan, Bitmap belakang, Bitmap utuh, Bitmap mono, int u) {
        Bitmap b = Bitmap.createBitmap(u, u, Bitmap.Config.ARGB_8888); Canvas c = new Canvas(b); Paint p = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG), g = new Paint(Paint.ANTI_ALIAS_FLAG); g.setStyle(Paint.Style.STROKE); g.setStrokeCap(Paint.Cap.ROUND); g.setStrokeJoin(Paint.Join.ROUND);
        final Paint pb = new Paint(Paint.ANTI_ALIAS_FLAG | Paint.FILTER_BITMAP_FLAG), pm = new Paint(Paint.ANTI_ALIAS_FLAG); pm.setXfermode(new PorterDuffXfermode(PorterDuff.Mode.DST_IN)); float m = u / 2f, r = u * .44f; Path f = Bentuk.buat(t.bentuk, m, m, r); int n = t.warna.length, w1 = t.warna[acak(glif != null ? glif : kunci) % n], w2 = w1; String y = t.gaya; boolean kena = !y.equals("polos") && !y.equals("garis"), gelapGlif = false;
        if (y.equals("gradasi")) { w1 = t.warna[0]; w2 = t.warna[n - 1]; } else if (y.equals("isi")) { w1 = w2 = t.warna[0]; }
        if (y.equals("isi") || y.equals("warna") || y.equals("gradasi")) {
            p.setColor(0x33000000); c.save(); c.translate(0, u * .022f); c.drawPath(f, p); c.restore(); p.setColor(0xFFFFFFFF); p.setShader(new LinearGradient(0, m - r, 0, m + r, w1, w2 == w1 ? Warna.campur(w1, 0xFF000000, .10f) : w2, Shader.TileMode.CLAMP)); c.drawPath(f, p); p.setShader(null);
        } else if (y.equals("empuk")) {  // seperti permen: cahaya di atas, bayangan di bawah
            p.setColor(0x40000000); c.save(); c.translate(0, u * .035f); c.drawPath(f, p); c.restore(); p.setColor(0xFFFFFFFF); p.setShader(new LinearGradient(0, m - r, 0, m + r, Warna.campur(w1, 0xFFFFFFFF, .30f), Warna.campur(w1, 0xFF000000, .16f), Shader.TileMode.CLAMP)); c.drawPath(f, p); p.setShader(null); Path d = Bentuk.buat(t.bentuk, m, m - u * .010f, r * .90f); p.setShader(new LinearGradient(0, m - r, 0, m + r, Warna.campur(w1, 0xFFFFFFFF, .14f), w1, Shader.TileMode.CLAMP)); c.drawPath(d, p); p.setShader(null); 
        } else if (y.equals("kaca")) {
            p.setColor(Warna.alfa(w1, (w1 >>> 24) / 255f < 1 ? (w1 >>> 24) / 255f : .24f)); c.drawPath(f, p); g.setStrokeWidth(u * .014f); g.setShader(new LinearGradient(0, m - r, 0, m + r, 0x99FFFFFF, 0x22FFFFFF, Shader.TileMode.CLAMP)); c.drawPath(f, g); g.setShader(null);
        } else if (y.equals("garis")) {
            p.setColor(Warna.alfa(t.terang ? 0xFFFFFFFF : 0xFF000000, .52f)); c.drawPath(f, p); g.setStrokeWidth(u * .026f); g.setColor(w1); c.drawPath(f, g);
        } else if (y.equals("tepi")) {  // isi putih atau gelap dengan bingkai warna
            p.setColor(t.warna[0]); c.drawPath(f, p); g.setStrokeWidth(u * .03f); g.setColor(t.aksen); c.drawPath(Bentuk.buat(t.bentuk, m, m, r * .97f), g);
        }
        int wg = y.equals("garis") ? w1 : y.equals("tepi") && n > 1 ? t.warna[1 + acak(glif != null ? glif : kunci) % (n - 1)] : t.glif;
        if (glif != null) {
            float q = r * (y.equals("polos") ? 1.55f : 1.02f); Path j = Glif.jalur(glif, m, m, q);
            if (y.equals("polos") && !t.terang) { g.setColor(0x55000000); g.setStrokeWidth(q / 24 * 2.3f); c.save(); c.translate(0, u * .012f); c.drawPath(j, g); c.restore(); }
            g.setColor(y.equals("polos") ? t.warna[acak(glif) % n] : wg); g.setStrokeWidth(q / 24 * (y.equals("empuk") ? 2.5f : 2.0f)); c.drawPath(j, g); return b;
        }
        if (mono != null) { gambarWarnai(c, p, mono, m, r * (kena ? 1.5f : 1.75f), y.equals("polos") ? t.warna[acak(kunci) % n] : wg, f, kena); return b; }
        if (depan != null) {  // ikon adaptif: lapisan depan-belakang dipotong mengikuti bentuk tema
            Bitmap k = Bitmap.createBitmap(u, u, Bitmap.Config.ARGB_8888); Canvas d = new Canvas(k); float l = r * 1.52f; RectF a = new RectF(m - l, m - l, m + l, m + l); float jr = y.equals("polos") || y.equals("garis") || y.equals("kaca") || y.equals("tepi") ? .90f : 1f; Path e = jr == 1f ? f : Bentuk.buat(t.bentuk, m, m, r * .84f); if (jr != 1f) { l *= .84f; a.set(m - l, m - l, m + l, m + l); }
            if (belakang != null) d.drawBitmap(belakang, null, a, pb); d.drawBitmap(depan, null, a, pb); Bitmap q = Bitmap.createBitmap(u, u, Bitmap.Config.ARGB_8888); p.setColor(0xFFFFFFFF); new Canvas(q).drawPath(e, p); d.drawBitmap(q, 0, 0, pm); c.drawBitmap(k, 0, 0, pb); return b;
        }
        if (utuh != null) { float l = r * (kena ? .70f : .86f); if (kena && !y.equals("kaca") && !y.equals("tepi")) { p.setColor(0xF2FFFFFF); c.drawPath(Bentuk.buat(t.bentuk, m, m, r * .90f), p); p.setColor(0xFFFFFFFF); } c.drawBitmap(utuh, null, new RectF(m - l, m - l, m + l, m + l), pb); }
        return b;
    }
    private static void gambarWarnai(Canvas c, Paint p, Bitmap b, float m, float l, int w, Path f, boolean potong) { c.save(); if (potong) c.clipPath(f); p.setColorFilter(new PorterDuffColorFilter(w, PorterDuff.Mode.SRC_IN)); c.drawBitmap(b, null, new RectF(m - l, m - l, m + l, m + l), p); p.setColorFilter(null); c.restore(); }

    void teks(Canvas c, String t, float x, float y, float u, int w, Typeface f, Paint.Align a, boolean bayang) {
        p.setTypeface(f); p.setTextSize(u); p.setTextAlign(a); p.setStyle(Paint.Style.FILL);
        if (bayang && Warna.terang(w) > .6f) { p.setColor(Warna.alfa(0xFF000000, .30f * (w >>> 24) / 255f)); c.drawText(t, x, y + u * .035f, p); }
        p.setColor(w); c.drawText(t, x, y, p);
    }
    float lebar(String t, float u, Typeface f) { p.setTypeface(f); p.setTextSize(u); return p.measureText(t); }
    String muat(String t, float u, Typeface f, float maks) { if (lebar(t, u, f) <= maks) return t; while (t.length() > 1 && lebar(t + "…", u, f) > maks) t = t.substring(0, t.length() - 1).trim(); return t + "…"; }

    /** Jam dan tanggal di kotak (l, a, r, b). w = lebar layar. */
    void jam(Canvas c, Tema t, long kini, int bat, float l, float a, float r, float b) {
        Calendar k = Calendar.getInstance(); k.setTimeInMillis(kini); int J = k.get(Calendar.HOUR_OF_DAY), M = k.get(Calendar.MINUTE); String jj = J < 10 ? "0" + J : "" + J, mm = M < 10 ? "0" + M : "" + M, hr = HARI[k.get(Calendar.DAY_OF_WEEK) - 1], tg = k.get(Calendar.DAY_OF_MONTH) + " " + BULAN[k.get(Calendar.MONTH)], ht = hr + ", " + tg;
        float w = r - l, x = (l + r) / 2, h = b - a; Typeface f = huruf(t.huruf), n = huruf("jakarta"); int T = t.teks, A = t.aksen; float kc = w * .046f; String gy = t.jam;
        if (gy.equals("tengah")) { float u = pas(jj + "." + mm, f, w * .62f, h * .56f); teks(c, jj + "." + mm, x, a + h * .62f, u, T, f, Paint.Align.CENTER, true); teks(c, ht, x, a + h * .62f + kc * 2.0f, kc, T, n, Paint.Align.CENTER, true); }
        else if (gy.equals("tumpuk")) { float u = pas("00", f, w * .46f, h * .48f); teks(c, jj, x, a + u * .80f, u, T, f, Paint.Align.CENTER, true); teks(c, mm, x, a + u * 1.66f, u, A, f, Paint.Align.CENTER, true); teks(c, ht, x, a + u * 1.66f + kc * 1.9f, kc, T, n, Paint.Align.CENTER, true); }
        else if (gy.equals("kiri")) { float q = l + w * .02f, u = pas(jj + "." + mm, f, w * .66f, h * .50f); teks(c, hr, q, a + h * .22f, kc * 1.25f, A, n, Paint.Align.LEFT, true); teks(c, jj + "." + mm, q, a + h * .22f + u * .92f, u, T, f, Paint.Align.LEFT, true); teks(c, tg, q, a + h * .22f + u * .92f + kc * 1.7f, kc, T, n, Paint.Align.LEFT, true); }
        else if (gy.equals("besar")) { float u = pas(jj + mm, f, w * .94f, h * .72f); float q = lebar(jj, u, f), z = lebar(mm, u, f), o = x - (q + z) / 2; teks(c, jj, o, a + h * .70f, u, T, f, Paint.Align.LEFT, true); teks(c, mm, o + q, a + h * .70f, u, A, f, Paint.Align.LEFT, true); teks(c, ht, x, a + h * .70f + kc * 1.8f, kc, T, n, Paint.Align.CENTER, true); }
        else if (gy.equals("kata")) {
            String s1 = KATA[J % 12], s2 = M == 0 ? "tepat" : M == 30 ? "" : "lewat", s3 = M == 0 ? "" : bilang(M); if (M == 30) { s1 = "setengah"; s2 = KATA[(J + 1) % 12]; s3 = ""; }
            String[] B = {s1, s2, s3}; float u = Math.min(pas("sembilan", f, w * .62f, h * .30f), h * .27f), y = a + u; for (int i = 0; i < 3; i++) if (B[i].length() > 0) { float v = Math.min(u, pas(B[i], f, w * .94f, u * 1.2f)); teks(c, B[i], l + w * .02f, y, v, i == 1 && M != 30 ? A : T, f, Paint.Align.LEFT, true); y += u * 1.02f; } teks(c, ht, l + w * .024f, y + kc * .1f, kc, T, n, Paint.Align.LEFT, true); }
        else if (gy.equals("jarum")) {
            float R = Math.min(h * .40f, w * .25f), y = a + R * 1.06f; p.setColor(Warna.alfa(t.terang ? 0xFFFFFFFF : 0xFF000000, .26f)); c.drawCircle(x, y, R, p);
            for (int i = 0; i < 12; i++) { double e = i * Math.PI / 6; g.setStrokeWidth(R * (i % 3 == 0 ? .034f : .018f)); g.setColor(Warna.alfa(T, i % 3 == 0 ? .95f : .55f)); float s = i % 3 == 0 ? .80f : .85f; c.drawLine(x + (float) Math.sin(e) * R * s, y - (float) Math.cos(e) * R * s, x + (float) Math.sin(e) * R * .92f, y - (float) Math.cos(e) * R * .92f, g); }
            tangan(c, x, y, R * .48f, (J % 12 + M / 60f) * Math.PI / 6, R * .070f, T); tangan(c, x, y, R * .72f, M * Math.PI / 30, R * .045f, A); p.setColor(T); c.drawCircle(x, y, R * .055f, p); teks(c, ht, x, y + R + kc * 1.9f, kc, T, n, Paint.Align.CENTER, true); }
        else if (gy.equals("cincin")) {
            float R = Math.min(h * .40f, w * .27f), y = a + R * 1.06f; g.setStrokeWidth(R * .085f); g.setColor(Warna.alfa(T, .22f)); c.drawCircle(x, y, R * .95f, g); g.setColor(A); c.drawArc(new RectF(x - R * .95f, y - R * .95f, x + R * .95f, y + R * .95f), -90, Math.max(2, M * 6), false, g); float u = pas(jj + "." + mm, f, R * 1.30f, R * .9f); teks(c, jj + "." + mm, x, y + u * .34f, u, T, f, Paint.Align.CENTER, true); teks(c, ht, x, y + R + kc * 1.9f, kc, T, n, Paint.Align.CENTER, true); }
        else if (gy.equals("kartu")) {
            float q = w * .27f, z = q * 1.12f, y = a + h * .08f, d = w * .035f; for (int i = 0; i < 2; i++) { float o = x + (i == 0 ? -q - d / 2 : d / 2); Path e = Bentuk.bulatSudut(o, y, o + q, y + z, q * .17f); p.setColor(Warna.alfa(t.terang ? 0xFFFFFFFF : 0xFF000000, .52f)); c.drawPath(e, p); String v = i == 0 ? jj : mm; float u = pas("00", f, q * .74f, z * .82f); p.setTypeface(f); p.setTextSize(u); teks(c, v, o + q / 2, y + z / 2 + u * .35f, u, i == 0 ? T : A, f, Paint.Align.CENTER, false); g.setStrokeWidth(q * .012f); g.setColor(0x55000000); c.drawLine(o, y + z / 2, o + q, y + z / 2, g); } teks(c, ht, x, y + z + kc * 1.9f, kc, T, n, Paint.Align.CENTER, true); }
        else {  // "papan": lembar kaca berisi jam, tanggal, baterai
            float z = h * .52f, y = a + h * .10f; Path e = Bentuk.bulatSudut(l, y, r, y + z, z * .28f); p.setColor(Warna.alfa(t.terang ? 0xFFFFFFFF : 0xFF000000, t.terang ? .78f : .56f)); c.drawPath(e, p); g.setStrokeWidth(w * .003f); g.setColor(0x44FFFFFF); c.drawPath(e, g); float u = pas(jj + "." + mm, f, w * .46f, z * .72f); teks(c, jj + "." + mm, l + w * .06f, y + z / 2 + u * .35f, u, T, f, Paint.Align.LEFT, false); float q = r - w * .06f; teks(c, hr, q, y + z * .34f, kc * 1.05f, A, n, Paint.Align.RIGHT, false); teks(c, tg, q, y + z * .34f + kc * 1.45f, kc * .95f, T, n, Paint.Align.RIGHT, false); teks(c, "Baterai " + bat + "%", q, y + z * .34f + kc * 2.85f, kc * .85f, Warna.alfa(T, .78f), n, Paint.Align.RIGHT, false); }
    }
    static String bilang(int m) { if (m < 12) return m == 0 ? "" : KATA[m]; if (m == 12) return "dua belas"; if (m < 20) return KATA[m - 10] + " belas"; String s = KATA[m / 10] + " puluh"; return m % 10 == 0 ? s : s + " " + KATA[m % 10]; }
    private void tangan(Canvas c, float x, float y, float p, double e, float t, int w) { g.setStrokeWidth(t); g.setColor(w); c.drawLine(x - (float) Math.sin(e) * p * .12f, y + (float) Math.cos(e) * p * .12f, x + (float) Math.sin(e) * p, y - (float) Math.cos(e) * p, g); }
    float pas(String t, Typeface f, float w, float h) { float u = 100; return Math.min(w / Math.max(1, lebar(t, u, f)) * u, h * 1.32f); }
    void dok(Canvas c, Tema t, float l, float a, float r, float b) {
        if (t.dok.equals("tanpa")) return; float w = r - l; Path e = t.dok.equals("penuh") ? Bentuk.bulatSudut(l - w, a, r + w, b + w, w * .01f) : Bentuk.bulatSudut(l, a, r, b, (b - a) * (t.dok.equals("pil") ? .5f : .32f)); p.setColor(Warna.alfa(t.terang ? 0xFFFFFFFF : 0xFF000000, t.terang ? .42f : .30f)); c.drawPath(e, p); if (!t.dok.equals("penuh")) { g.setStrokeWidth(w * .003f); g.setColor(0x3CFFFFFF); c.drawPath(e, g); }
    }
}
