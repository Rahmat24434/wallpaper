package id.urusanku.tema;
import java.util.ArrayList;
import java.util.List;
public final class Tema {
    public String id, nama, kelompok, latar, bentuk, gaya, jam, huruf, dok; public int[] warna; public int glif, teks, aksen; public float ukuran; public boolean terang;
    static int w(String s) { long v = Long.parseLong(s, 16); return (int) (s.length() <= 6 ? 0xFF000000L | v : v); }
    /** id|nama|kelompok|latar|bentuk|gaya|warna,..|glif|aksen|teks|jam|huruf|dok|ukuran */
    public static List<Tema> urai(String isi) {
        List<Tema> L = new ArrayList<Tema>();
        for (String b : isi.split("\n")) {
            b = b.trim(); if (b.length() == 0 || b.charAt(0) == '#') continue; String[] p = b.split("\\|"); Tema t = new Tema();
            t.id = p[0]; t.nama = p[1]; t.kelompok = p[2]; t.latar = p[3]; t.bentuk = p[4]; t.gaya = p[5]; String[] c = p[6].split(","); t.warna = new int[c.length]; for (int i = 0; i < c.length; i++) t.warna[i] = w(c[i]);
            t.glif = w(p[7]); t.aksen = w(p[8]); t.teks = w(p[9]); t.jam = p[10]; t.huruf = p[11]; t.dok = p[12]; t.ukuran = Float.parseFloat(p[13]);
            t.terang = Warna.terang(t.teks) < .5f; L.add(t);
        }
        return L;
    }
}
