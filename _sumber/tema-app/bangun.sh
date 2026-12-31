#!/bin/bash
cd /home/claude/walpaper/tema-app; B=/usr/lib/android-sdk/build-tools/debian; A=/usr/lib/android-sdk/platforms/android-23/android.jar; K=/home/claude/work/kunci; rm -r out 2>/dev/null || true; mkdir -p out/kelas
R=/home/claude/wallpaper-repo; mkdir -p assets/latar/k; for w in $(grep -v '^#' assets/tema.txt | cut -d'|' -f4); do cp $R/hp/$w.webp assets/latar/; cp $R/kecil/$w.webp assets/latar/k/; done
aapt2 compile --dir res -o out/res.zip; aapt2 link -o out/a.apk -I $A --manifest AndroidManifest.xml -A assets --java out/gen -0 webp -0 ttf out/res.zip
javac -nowarn -source 8 -target 8 -bootclasspath $A -classpath $A -d out/kelas src/id/urusanku/tema/*.java 2>&1 | grep -v "Picked\|warning\|^Note" || true
(cd out && (which d8 >/dev/null && d8 --release --min-api 21 --lib $A --output . $(find kelas -name "*.class") || $B/dx --dex --min-sdk-version=21 --output=classes.dex kelas) 2>&1 | grep -v Picked; zip -q a.apk classes.dex)
zipalign -f 4 out/a.apk out/b.apk; apksigner sign --ks $K/tabalong.jks --ks-pass file:$K/sandi.txt --v1-signing-enabled true --v2-signing-enabled true --out out/Tema-HP-Urusanku.apk out/b.apk 2>&1 | grep -v Picked || true
apksigner verify --verbose --print-certs out/Tema-HP-Urusanku.apk 2>&1 | grep -v "Picked\|WARNING" | head -8; ls -la out/*.apk; aapt2 dump badging out/Tema-HP-Urusanku.apk 2>/dev/null | head -12
