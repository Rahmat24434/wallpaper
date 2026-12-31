package id.urusanku.tema;
import android.graphics.Path;
/** Bentuk ikon di kotak satuan berpusat (cx, cy) dengan jari-jari r. */
final class Bentuk {
    static Path buat(String n, float cx, float cy, float r) {
        Path p = new Path();
        if (n.equals("bulat")) { p.addCircle(cx, cy, r, Path.Direction.CW); return p; }
        if (n.equals("kotak")) return sudut(p, cx, cy, r * .96f, .30f, .30f, .30f, .30f);
        if (n.equals("lembut")) return sudut(p, cx, cy, r * .96f, .62f, .62f, .62f, .62f);
        if (n.equals("daun")) return sudut(p, cx, cy, r * .96f, .92f, .22f, .92f, .22f);
        if (n.equals("tetes")) return sudut(p, cx, cy, r * .97f, .98f, .98f, .24f, .98f);
        if (n.equals("lengkung")) return sudut(p, cx, cy, r * .96f, .98f, .98f, .34f, .34f);
        int m = 144;
        for (int i = 0; i < m; i++) {
            double a = i * 2 * Math.PI / m; double k = 1, x, y; double c = Math.cos(a), s = Math.sin(a);
            if (n.equals("super")) { double e = 2 / 4.6; x = Math.signum(c) * Math.pow(Math.abs(c), e) * .955; y = Math.signum(s) * Math.pow(Math.abs(s), e) * .955; }
            else {
                if (n.equals("bunga")) k = .915 + .085 * Math.cos(a * 8);
                else if (n.equals("awan")) k = .90 + .10 * Math.cos(a * 4 + Math.PI);
                else if (n.equals("segi6")) { double b = (a + Math.PI / 6) % (Math.PI / 3) - Math.PI / 6; double h = .90 / Math.cos(b); k = h - .085 * Math.pow(Math.abs(b) / (Math.PI / 6), 5); }
                else if (n.equals("wajik")) { double q = 1.0 / Math.pow(Math.pow(Math.abs(c), 1.35) + Math.pow(Math.abs(s), 1.35), 1 / 1.35); k = q * 1.06; }
                else if (n.equals("bintang")) k = .90 + .10 * Math.cos(a * 5 + Math.PI / 2 * 5 - Math.PI / 2 * 0);
                x = c * k; y = s * k;
            }
            float X = (float) (cx + x * r), Y = (float) (cy + y * r); if (i == 0) p.moveTo(X, Y); else p.lineTo(X, Y);
        }
        p.close(); return p;
    }
    static Path sudut(Path p, float cx, float cy, float r, float a, float b, float c, float d) {
        float k = .5523f, l = cx - r, t = cy - r, R = cx + r, B = cy + r; a *= r; b *= r; c *= r; d *= r;
        p.moveTo(l + a, t); p.lineTo(R - b, t); p.cubicTo(R - b + b * k, t, R, t + b - b * k, R, t + b); p.lineTo(R, B - c); p.cubicTo(R, B - c + c * k, R - c + c * k, B, R - c, B); p.lineTo(l + d, B); p.cubicTo(l + d - d * k, B, l, B - d + d * k, l, B - d); p.lineTo(l, t + a); p.cubicTo(l, t + a - a * k, l + a - a * k, t, l + a, t); p.close(); return p;
    }
    static Path bulatSudut(float l, float t, float R, float B, float s) { Path p = new Path(); s = Math.min(s, Math.min(R - l, B - t) / 2); float k = .5523f; p.moveTo(l + s, t); p.lineTo(R - s, t); p.cubicTo(R - s + s * k, t, R, t + s - s * k, R, t + s); p.lineTo(R, B - s); p.cubicTo(R, B - s + s * k, R - s + s * k, B, R - s, B); p.lineTo(l + s, B); p.cubicTo(l + s - s * k, B, l, B - s + s * k, l, B - s); p.lineTo(l, t + s); p.cubicTo(l, t + s - s * k, l + s - s * k, t, l + s, t); p.close(); return p; }
}
