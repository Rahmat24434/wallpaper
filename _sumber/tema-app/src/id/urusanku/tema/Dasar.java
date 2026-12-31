package id.urusanku.tema;
import android.app.Activity;
import android.app.ActivityOptions;
import android.app.WallpaperManager;
import android.content.*;
import android.content.pm.*;
import android.graphics.*;
import android.graphics.drawable.*;
import android.net.Uri;
import android.os.*;
import android.provider.AlarmClock;
import android.provider.Settings;
import android.view.*;
import android.widget.Toast;
import java.io.*;
import java.lang.reflect.Method;
import java.util.*;
import java.util.concurrent.*;
/** Penghubung Android: satu View penuh layar, sisanya di Layar. */
public class Dasar extends Activity implements Sistem {
    static List<Apl> simpananApl; Layar layar; Kanvas k; SharedPreferences sp; final Handler h = new Handler(Looper.getMainLooper()); final ExecutorService latar = Executors.newFixedThreadPool(2); BroadcastReceiver rc, rp; int bat = 100; boolean hidup;
    boolean diRumah() { return false; }
    final class Kanvas extends View {
        Kanvas(Context c) { super(c); setFocusable(true); }
        @Override protected void onSizeChanged(int w, int h, int a, int b) { ukur(); }
        void ukur() { int a = Dasar.this.batang("status_bar_height"), b = 0; if (Build.VERSION.SDK_INT >= 23) { WindowInsets i = getRootWindowInsets(); if (i != null) { a = Math.max(i.getSystemWindowInsetTop(), 0); b = i.getSystemWindowInsetBottom(); if (b > getHeight() / 4) b = 0; } } layar.ukur(getWidth(), getHeight(), a, b); }
        @Override public WindowInsets onApplyWindowInsets(WindowInsets i) { post(new Runnable() { public void run() { ukur(); invalidate(); } }); return super.onApplyWindowInsets(i); }
        @Override protected void onDraw(Canvas c) { try { layar.gambar(c); } catch (Throwable e) { darurat(e); } }
        @Override public boolean onTouchEvent(MotionEvent e) {
            try { switch (e.getActionMasked()) { case MotionEvent.ACTION_DOWN: layar.turun(e.getX(), e.getY()); break; case MotionEvent.ACTION_MOVE: layar.gerak(e.getX(), e.getY()); break; case MotionEvent.ACTION_UP: layar.naik(e.getX(), e.getY()); break; case MotionEvent.ACTION_CANCEL: layar.batalSentuh(); break; default: } } catch (Throwable x) { darurat(x); } return true;
        }
    }
    int gagal; void darurat(Throwable e) { android.util.Log.e("TemaHP", "galat", e); if (++gagal == 3) { sp.edit().remove("depan").remove("dok").remove("tema").apply(); Toast.makeText(this, "Tampilan disetel ulang", Toast.LENGTH_SHORT).show(); layar = new Layar(this, diRumah()); k.ukur(); muat(); } else if (gagal > 12) finish(); }
    int batang(String n) { int i = getResources().getIdentifier(n, "dimen", "android"); return i > 0 ? getResources().getDimensionPixelSize(i) : 0; }
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b); sp = getSharedPreferences("tema", MODE_PRIVATE); Window w = getWindow(); w.addFlags(WindowManager.LayoutParams.FLAG_DRAWS_SYSTEM_BAR_BACKGROUNDS); w.setStatusBarColor(0); w.setNavigationBarColor(0); try { Window.class.getMethod("setNavigationBarContrastEnforced", boolean.class).invoke(w, false); } catch (Throwable e) { /* sebelum Android 10 */ }
        if (Build.VERSION.SDK_INT >= 28) try { WindowManager.LayoutParams p = w.getAttributes(); WindowManager.LayoutParams.class.getField("layoutInDisplayCutoutMode").setInt(p, 1); w.setAttributes(p); } catch (Throwable e) { /* tanpa takik */ }
        layar = new Layar(this, diRumah()); k = new Kanvas(this); k.setSystemUiVisibility(View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION); setContentView(k); muat();
        rc = new BroadcastReceiver() { public void onReceive(Context c, Intent i) { if (Intent.ACTION_BATTERY_CHANGED.equals(i.getAction())) bat = Math.round(100f * i.getIntExtra("level", 100) / Math.max(1, i.getIntExtra("scale", 100))); segarkan(); } }; IntentFilter f = new IntentFilter(Intent.ACTION_TIME_TICK); f.addAction(Intent.ACTION_TIME_CHANGED); f.addAction(Intent.ACTION_TIMEZONE_CHANGED); f.addAction(Intent.ACTION_BATTERY_CHANGED); registerReceiver(rc, f);
        rp = new BroadcastReceiver() { public void onReceive(Context c, Intent i) { simpananApl = null; muat(); } }; IntentFilter q = new IntentFilter(Intent.ACTION_PACKAGE_ADDED); q.addAction(Intent.ACTION_PACKAGE_REMOVED); q.addAction(Intent.ACTION_PACKAGE_CHANGED); q.addDataScheme("package"); registerReceiver(rp, q);
        if (Build.VERSION.SDK_INT >= 33) try { Class<?> cb = Class.forName("android.window.OnBackInvokedCallback"); Object d = Activity.class.getMethod("getOnBackInvokedDispatcher").invoke(this); Object x = java.lang.reflect.Proxy.newProxyInstance(cb.getClassLoader(), new Class<?>[]{cb}, new java.lang.reflect.InvocationHandler() { public Object invoke(Object o, Method m, Object[] a) { if (m.getName().equals("onBackInvoked")) onBackPressed(); if (m.getName().equals("hashCode")) return 7; if (m.getName().equals("equals")) return o == a[0]; return m.getName().equals("toString") ? "kembali" : null; } }); Class.forName("android.window.OnBackInvokedDispatcher").getMethod("registerOnBackInvokedCallback", int.class, cb).invoke(d, 0, x); } catch (Throwable e) { /* cara lama tetap jalan */ }
    }
    void muat() { latar.execute(new Runnable() { public void run() { final List<Apl> L = simpananApl != null ? simpananApl : cariApl(); simpananApl = L; h.post(new Runnable() { public void run() { try { layar.muatUlang(); } catch (Throwable e) { darurat(e); } } }); } }); }
    List<Apl> cariApl() {
        List<Apl> L = new ArrayList<Apl>(); PackageManager m = getPackageManager(); Intent i = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER); for (ResolveInfo r : m.queryIntentActivities(i, 0)) { try { Apl a = new Apl(); a.paket = r.activityInfo.packageName; a.kunci = a.paket + "/" + r.activityInfo.name; CharSequence n = r.loadLabel(m); a.nama = n == null ? a.paket : n.toString().replace('\n', ' ').trim(); a.glif = Glif.dari(a.paket); L.add(a); } catch (Throwable e) { /* lewati */ } }
        // aplikasi bawaan dikenali dari tugasnya, bukan hanya namanya
        tandai(L, m, new Intent(Intent.ACTION_DIAL), "telepon"); tandai(L, m, new Intent(Intent.ACTION_SENDTO, Uri.parse("smsto:")), "pesan"); tandai(L, m, new Intent("android.media.action.STILL_IMAGE_CAMERA"), "kamera"); tandai(L, m, new Intent(Intent.ACTION_VIEW, Uri.parse("https://urusanku.id/")), "peramban"); tandai(L, m, new Intent(Settings.ACTION_SETTINGS), "setelan"); tandai(L, m, new Intent(AlarmClock.ACTION_SHOW_ALARMS), "jam"); return L;
    }
    void tandai(List<Apl> L, PackageManager m, Intent i, String g) { try { ResolveInfo r = m.resolveActivity(i, PackageManager.MATCH_DEFAULT_ONLY); if (r == null || r.activityInfo == null || "android".equals(r.activityInfo.packageName)) return; for (Apl a : L) if (g.equals(a.glif)) return; for (Apl a : L) if (a.paket.equals(r.activityInfo.packageName) && a.glif == null) { a.glif = g; return; } } catch (Throwable e) { /* abaikan */ } }
    ComponentName kn(Apl a) { return ComponentName.unflattenFromString(a.kunci); }
    @Override protected void onResume() { super.onResume(); hidup = true; gagal = 0; if (!layar.aktif.id.equals(sp.getString("tema", layar.aktif.id))) layar.muatUlang(); segarkan(); }
    @Override protected void onPause() { super.onPause(); hidup = false; layar.batalSentuh(); }
    @Override protected void onNewIntent(Intent i) { super.onNewIntent(i); if (Intent.ACTION_MAIN.equals(i.getAction()) && hidup | diRumah()) layar.rumahDitekan(); }
    @Override protected void onDestroy() { try { unregisterReceiver(rc); unregisterReceiver(rp); } catch (Throwable e) { /* sudah */ } latar.shutdownNow(); super.onDestroy(); }
    @Override public void onBackPressed() { if (!layar.kembali()) finish(); }
    @Override public void onTrimMemory(int t) { if (t >= TRIM_MEMORY_COMPLETE) layar.tembolok.clear(); }
    // ---------- Sistem ----------
    public List<Apl> daftar() { return simpananApl == null ? new ArrayList<Apl>() : new ArrayList<Apl>(simpananApl); }
    static Bitmap jadi(Drawable d, int u) { if (d == null) return null; Bitmap b = Bitmap.createBitmap(u, u, Bitmap.Config.ARGB_8888); Canvas c = new Canvas(b); d.setBounds(0, 0, u, u); d.draw(c); return b; }
    public void muatIkon(Apl a, int u) {
        try { Drawable d = getPackageManager().getActivityIcon(kn(a)); if (Build.VERSION.SDK_INT >= 26 && d.getClass().getName().equals("android.graphics.drawable.AdaptiveIconDrawable")) { Class<?> c = d.getClass(); a.depan = jadi((Drawable) c.getMethod("getForeground").invoke(d), u); a.belakang = jadi((Drawable) c.getMethod("getBackground").invoke(d), u); if (a.depan == null) a.utuh = jadi(d, u); } else a.utuh = jadi(d, u); }
        catch (Throwable e) { try { a.utuh = jadi(getPackageManager().getDefaultActivityIcon(), u); } catch (Throwable x) { /* kosong */ } }
    }
    public void buka(Apl a, float x, float y) { try { Intent i = new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_LAUNCHER).setComponent(kn(a)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_RESET_TASK_IF_NEEDED); int r = k.getWidth() / 8; startActivity(i, ActivityOptions.makeScaleUpAnimation(k, (int) x - r / 2, (int) y - r / 2, r, r).toBundle()); } catch (Throwable e) { Toast.makeText(this, "Aplikasi itu tidak bisa dibuka", Toast.LENGTH_SHORT).show(); } }
    void mulai(Intent i) { try { startActivity(i.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Throwable e) { Toast.makeText(this, "Tidak tersedia di HP ini", Toast.LENGTH_SHORT).show(); } }
    public void info(Apl a) { mulai(new Intent(Settings.ACTION_APPLICATION_DETAILS_SETTINGS, Uri.fromParts("package", a.paket, null))); }
    public void copot(Apl a) { mulai(new Intent(Intent.ACTION_DELETE, Uri.fromParts("package", a.paket, null))); }
    public void bukaJam() { mulai(new Intent(AlarmClock.ACTION_SHOW_ALARMS)); }
    public void bukaSitus() { mulai(new Intent(Intent.ACTION_VIEW, Uri.parse("https://urusanku.id/wallpaper/"))); }
    public boolean sudahUtama() { try { ResolveInfo r = getPackageManager().resolveActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), PackageManager.MATCH_DEFAULT_ONLY); return r != null && getPackageName().equals(r.activityInfo.packageName); } catch (Throwable e) { return false; } }
    public void jadikanUtama() {
        if (Build.VERSION.SDK_INT >= 29 && !sudahUtama()) try { Object m = getSystemService("role"); Class<?> c = Class.forName("android.app.role.RoleManager"); if ((Boolean) c.getMethod("isRoleAvailable", String.class).invoke(m, "android.app.role.HOME")) { startActivityForResult((Intent) c.getMethod("createRequestRoleIntent", String.class).invoke(m, "android.app.role.HOME"), 7); return; } } catch (Throwable e) { /* pakai cara di bawah */ }
        try { startActivity(new Intent(Settings.ACTION_HOME_SETTINGS)); } catch (Throwable e) { mulai(Intent.createChooser(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME), "Pilih layar utama")); }
    }
    @Override protected void onActivityResult(int q, int r, Intent i) { if (q == 7) { if (sudahUtama()) startActivity(new Intent(Intent.ACTION_MAIN).addCategory(Intent.CATEGORY_HOME).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); else if (Build.VERSION.SDK_INT >= 29) try { startActivity(new Intent(Settings.ACTION_HOME_SETTINGS)); } catch (Throwable e) { /* abaikan */ } } segarkan(); }
    public void pasangWallpaper(final Tema t) {
        final Point u = new Point(); getWindowManager().getDefaultDisplay().getRealSize(u); Toast.makeText(this, "Memasang " + t.nama + "…", Toast.LENGTH_SHORT).show(); latar.execute(new Runnable() { public void run() {
            boolean ok = false; try { int w = Math.min(u.x, u.y), hh = Math.max(u.x, u.y); Bitmap a = gambar("latar/" + t.latar + ".webp", w, hh), b = Bitmap.createBitmap(w, hh, Bitmap.Config.ARGB_8888); Layar.tutupi(new Canvas(b), a, w, hh, new Paint(Paint.FILTER_BITMAP_FLAG)); WallpaperManager m = WallpaperManager.getInstance(Dasar.this); try { m.suggestDesiredDimensions(w, hh); } catch (Throwable e) { /* tidak wajib */ }
                if (Build.VERSION.SDK_INT >= 24) try { WallpaperManager.class.getMethod("setBitmap", Bitmap.class, Rect.class, boolean.class, int.class).invoke(m, b, null, true, 3); ok = true; } catch (Throwable e) { /* beberapa HP menolak layar kunci */ } if (!ok) { m.setBitmap(b); ok = true; } } catch (Throwable e) { android.util.Log.e("TemaHP", "wallpaper", e); }
            final boolean o = ok; h.post(new Runnable() { public void run() { if (!o) Toast.makeText(Dasar.this, "Wallpaper tidak bisa dipasang di HP ini", Toast.LENGTH_LONG).show(); segarkan(); } }); } });
    }
    public void bukaNotifikasi() { try { Object o = getSystemService("statusbar"); Class.forName("android.app.StatusBarManager").getMethod("expandNotificationsPanel").invoke(o); } catch (Throwable e) { /* tidak didukung */ } }
    public Bitmap gambar(String n, int w, int hh) { InputStream i = null; try { BitmapFactory.Options o = new BitmapFactory.Options(); o.inJustDecodeBounds = true; i = getAssets().open(n); BitmapFactory.decodeStream(i, null, o); i.close(); int s = 1; while (o.outWidth / (s * 2) >= w && o.outHeight / (s * 2) >= hh) s *= 2; o = new BitmapFactory.Options(); o.inSampleSize = s; i = getAssets().open(n); return BitmapFactory.decodeStream(i, null, o); } catch (IOException e) { return null; } finally { try { if (i != null) i.close(); } catch (IOException e) { /* abaikan */ } } }
    public Typeface huruf(String n) { try { return Typeface.createFromAsset(getAssets(), "huruf/" + n + ".ttf"); } catch (Throwable e) { return Typeface.DEFAULT; } }
    public byte[] aset(String n) { try { InputStream i = getAssets().open(n); ByteArrayOutputStream o = new ByteArrayOutputStream(); byte[] b = new byte[8192]; int r; while ((r = i.read(b)) > 0) o.write(b, 0, r); i.close(); return o.toByteArray(); } catch (IOException e) { return new byte[0]; } }
    public String baca(String a, String b) { return sp.getString(a, b); }
    public void simpan(String a, String b) { sp.edit().putString(a, b).apply(); }
    public long kini() { return System.currentTimeMillis(); }
    public int baterai() { return bat; }
    public void segarkan() { if (k != null) { if (Build.VERSION.SDK_INT >= 16) k.postInvalidateOnAnimation(); terangBatang(); } }
    int batangLama = -1; void terangBatang() { boolean g = layar.mode == Layar.RUMAH && layar.aktif.terang || layar.mode == Layar.LIHAT && layar.lihat.terang; int v = View.SYSTEM_UI_FLAG_LAYOUT_STABLE | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION | (g && Build.VERSION.SDK_INT >= 23 ? 0x2000 : 0) | (g && Build.VERSION.SDK_INT >= 26 ? 0x10 : 0); if (v != batangLama) { batangLama = v; k.setSystemUiVisibility(v); } }
    public void getar() { k.performHapticFeedback(HapticFeedbackConstants.LONG_PRESS); }
    public void tunda(Runnable r, long ms) { h.postDelayed(r, ms); }
    public void batal(Runnable r) { h.removeCallbacks(r); }
    public void diLatar(Runnable r) { try { latar.execute(r); } catch (RejectedExecutionException e) { /* sedang ditutup */ } }
}
