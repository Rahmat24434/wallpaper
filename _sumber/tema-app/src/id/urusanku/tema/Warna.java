package id.urusanku.tema;
final class Warna {
    static float terang(int c) { return (.299f * (c >> 16 & 255) + .587f * (c >> 8 & 255) + .114f * (c & 255)) / 255f; }
    static int alfa(int c, float a) { return (Math.round(Math.max(0, Math.min(1, a)) * 255) << 24) | (c & 0xFFFFFF); }
    static int campur(int a, int b, float t) { int o = 0; for (int s = 0; s < 32; s += 8) { int x = a >>> s & 255, y = b >>> s & 255; o |= Math.round(x + (y - x) * t) << s; } return o; }
}
