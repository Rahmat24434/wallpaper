package id.urusanku.tema;
import android.graphics.Path;
import java.util.HashMap;
/** Gambar ikon garis (Lucide, lisensi ISC): "nama M x y L x y C ... Z" per baris, kotak 24x24. */
final class Glif {
    static final HashMap<String, float[]> D = new HashMap<String, float[]>();
    static void muat(String s) {
        for (String b : s.split("\n")) { if (b.trim().length() == 0) continue; String[] p = b.trim().split(" "); float[] f = new float[p.length - 1]; for (int i = 1; i < p.length; i++) { char c = p[i].charAt(0); f[i - 1] = c == 'M' ? 1e6f : c == 'L' ? 2e6f : c == 'C' ? 3e6f : c == 'Z' ? 4e6f : Float.parseFloat(p[i]); } D.put(p[0], f); }
    }
    static Path jalur(String n, float cx, float cy, float u) {
        float[] f = D.get(n); Path p = new Path(); if (f == null) return p; float k = u / 24f, x = cx - u / 2, y = cy - u / 2; int i = 0;
        while (i < f.length) {
            float c = f[i++];
            if (c == 1e6f) { p.moveTo(x + f[i] * k, y + f[i + 1] * k); i += 2; } else if (c == 2e6f) { p.lineTo(x + f[i] * k, y + f[i + 1] * k); i += 2; }
            else if (c == 3e6f) { p.cubicTo(x + f[i] * k, y + f[i + 1] * k, x + f[i + 2] * k, y + f[i + 3] * k, x + f[i + 4] * k, y + f[i + 5] * k); i += 6; } else p.close();
        }
        return p;
    }
    // potongan nama paket -> ikon
    static final String[][] P = { {"dialer", "telepon"}, {".phone", "telepon"}, {"incallui", "telepon"}, {"contact", "kontak"}, {"mms", "pesan"}, {"messaging", "pesan"}, {"messages", "pesan"}, {"camera", "kamera"}, {"gallery", "galeri"}, {".photos", "galeri"}, {"com.android.settings", "setelan"}, {"chrome", "peramban"}, {"browser", "peramban"}, {"firefox", "peramban"}, {"deskclock", "jam"}, {"clockpackage", "jam"}, {".clock", "jam"}, {"calendar", "kalender"}, {"calculator", "kalkulator"}, {"filemanager", "berkas"}, {"documentsui", "berkas"}, {"myfiles", "berkas"}, {".files", "berkas"}, {"fileexplorer", "berkas"}, {"youtube.music", "musik"}, {"music", "musik"}, {"maps", "peta"}, {"google.android.gm", "surat"}, {"email", "surat"}, {"vending", "toko"}, {"samsungapps", "toko"}, {"appstore", "toko"}, {".market", "toko"}, {"mipicks", "toko"}, {"youtube", "video"}, {"video", "video"}, {"notes", "catatan"}, {"notepad", "catatan"}, {"google.android.keep", "catatan"}, {"memo", "catatan"}, {"recorder", "perekam"}, {"weather", "cuaca"}, {"health", "kesehatan"}, {"fitness", "kesehatan"}, {"wallet", "dompet"}, {"compass", "kompas"}, {"fmradio", "radio"}, {"radio", "radio"}, {"themes", "tema"}, {"thememanager", "tema"}, {"id.urusanku.tema", "tema"}, {"drive", "awan"}, {"cloud", "awan"}, {"translate", "bahasa"}, {"securitycenter", "aman"}, {"cleaner", "aman"}, {"lool", "aman"}, {"tachyon", "panggilvideo"}, {"meetings", "panggilvideo"}, {"google.android.googlequicksearchbox", "cari"}, {"stk", "sim"}, {"download", "unduh"} };
    static String dari(String paket) { String s = paket.toLowerCase(); if (s.contains("musically") || s.contains("spotify") || s.contains("whatsapp") || s.contains("telegram") || s.contains("tokopedia") || s.contains("facebook") || s.contains("smule") || s.contains("game")) return null; if (s.contains("apps.docs") && !s.contains("editors")) return "awan"; if (s.contains("apps.docs")) return null; for (String[] p : P) if (s.contains(p[0])) return p[1]; return null; }
}
