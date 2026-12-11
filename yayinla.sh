#!/usr/bin/env bash
# ORTAK YAYIN ADIMI (11.12.2026, paket117; tek yayinci asamali gecis). Yeni is akislari commit icin bunu kullanir:
#   bash yayinla.sh "Commit mesaji [skip ci]" data/klasor/dosya.json data/klasor/dosya.md ...
# - Yalniz verilen yollar eklenir (var olanlar); klasor ya da genis yol VERMEYIN (wf_denetim.py dar yol bekler).
# - Degisiklik yoksa sessizce cikar. Push reddedilirse jitter'li pull --rebase ile 5 kez dener; olmazsa hata verir.
set -u
mesaj="$1"; shift
git config user.name "${YAYIN_AD:-bist-veri-bot}"
git config user.email "actions@users.noreply.github.com"
for y in "$@"; do [ -e "$y" ] && git add "$y"; done
git diff --staged --quiet && exit 0
git commit -m "$mesaj"
for i in 1 2 3 4 5; do
  git push && exit 0
  sleep $(( (RANDOM % 8) + 3 ))
  git pull --rebase origin main || { git rebase --abort 2>/dev/null; git pull --rebase -X theirs origin main; }
done
echo "yayinla.sh: push 5 denemede basarisiz" >&2
exit 1
