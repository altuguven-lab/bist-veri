#!/usr/bin/env bash
# ORTAK YAYIN ADIMI (11.12.2026, paket117; tek yayinci asamali gecis). Yeni is akislari commit icin bunu kullanir:
#   bash yayinla.sh "Commit mesaji [skip ci]" data/klasor/dosya.json data/klasor/dosya.md ...
# - Yalniz verilen yollar eklenir (var olanlar); klasor ya da genis yol VERMEYIN (wf_denetim.py dar yol bekler).
# - Degisiklik yoksa sessizce cikar. Push reddedilirse jitter'li pull --rebase ile 5 kez dener; olmazsa hata verir.
# - Ayri dosyalar otomatik birlesir; AYNI dosyada cakisma olursa cikis kodu 3 ile acik hata verir (hic bir taraf sessizce dusmez).
set -u
YAYIN_BEKLE_TABAN="${YAYIN_BEKLE_TABAN:-3}"
mesaj="$1"; shift
git config user.name "${YAYIN_AD:-bist-veri-bot}"
git config user.email "actions@users.noreply.github.com"
for y in "$@"; do [ -e "$y" ] && git add "$y"; done
git diff --staged --quiet && exit 0
git commit -m "$mesaj"
for i in 1 2 3 4 5; do
  git push && exit 0
  sleep $(( YAYIN_BEKLE_TABAN + (RANDOM % 8) ))
  if ! git pull --rebase origin main; then
    # 11.12 (paket120; kurul P0): ayni dosyada cakisma -> SESSIZCE secmek yok (-X theirs kaldirildi). Acik hata; is akisi
    # yeniden calistirilinca guncel girdilerden yeniden uretir.
    echo "yayinla.sh: CAKISMA - ayni dosyayi baska bir is akisi degistirmis:" >&2
    git diff --name-only --diff-filter=U >&2
    git rebase --abort 2>/dev/null
    exit 3
  fi
done
echo "yayinla.sh: push 5 denemede basarisiz" >&2
exit 1
