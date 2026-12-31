#!/bin/bash
set -euo pipefail
rm pasang.sh
cat kirim.zip.?? > kirim.zip
rm kirim.zip.??
echo '179c972b99c733e1bdc2a4461c08296d0aabf33b5e8e5bf1d457684532aac0e1  kirim.zip' | sha256sum -c
unzip -oq kirim.zip
rm kirim.zip
rm -f 'sumber.zip'
git config user.name 'github-actions[bot]'
git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
git add -A
git commit -qm 'Galeri wallpaper dan tema HP'
git push
