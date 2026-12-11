#!/bin/bash
# katki_gunlugu_olustur.sh
#
# Bu depodaki (repo) commit geçmişinden otomatik bir "Katkı Günlüğü"
# oluşturur / günceller. Her yeni commit attığınızda (siz veya ekip
# arkadaşlarınız) bu scripti tekrar çalıştırmanız yeterli; dosya
# güncel commit geçmişine göre yeniden yazılır.
#
# Kullanım:
#   1) Bu dosyayı repo'nun ana klasörüne koyun.
#   2) Terminalde repo klasöründeyken çalıştırın:
#        bash katki_gunlugu_olustur.sh
#   3) Oluşan KATKI_GUNLUGU.md dosyasını da commit'leyin.

set -e

OUT="KATKI_GUNLUGU.md"

{
  echo "# Katkı Günlüğü"
  echo
  echo "_Bu dosya $(date '+%d.%m.%Y %H:%M') tarihinde commit geçmişinden otomatik olarak oluşturulmuştur._"
  echo

  echo "## Katkı Sağlayanlara Göre Özet"
  echo
  echo "| Kişi | Commit Sayısı |"
  echo "|---|---|"
  git shortlog -sn --all | awk -F'\t' '{gsub(/^[ \t]+|[ \t]+$/, "", $1); printf "| %s | %s |\n", $2, $1}'
  echo

  echo "## Kronolojik Commit Listesi"
  echo
  echo "| Tarih | Kişi | Açıklama |"
  echo "|---|---|---|"
  git log --all --date=format:'%d.%m.%Y %H:%M' --pretty=format:'| %ad | %an | %s |'
  echo
} > "$OUT"

echo "Katkı günlüğü güncellendi: $OUT"
