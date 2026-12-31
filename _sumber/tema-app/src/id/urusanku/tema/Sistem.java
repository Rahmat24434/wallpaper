package id.urusanku.tema;
import android.graphics.Bitmap;
import android.graphics.Typeface;
import java.util.List;
/** Jembatan ke sistem Android. Tampilan (Layar) hanya memakai ini, supaya bisa diuji di komputer. */
public interface Sistem {
    final class Apl { public String kunci, nama, paket; public String glif; public Bitmap depan, belakang, utuh, mono; public boolean dimuat; }
    List<Apl> daftar();
    void muatIkon(Apl a, int ukuran);
    void buka(Apl a, float x, float y);
    void info(Apl a);
    void copot(Apl a);
    void pasangWallpaper(Tema t);
    void jadikanUtama();
    boolean sudahUtama();
    void bukaNotifikasi();
    void bukaJam();
    void bukaSitus();
    Bitmap gambar(String aset, int lebar, int tinggi);
    Typeface huruf(String nama);
    byte[] aset(String nama);
    String baca(String k, String bawaan);
    void simpan(String k, String v);
    long kini();
    int baterai();
    void segarkan();
    void getar();
    void tunda(Runnable r, long ms);
    void batal(Runnable r);
    void diLatar(Runnable r);
}
