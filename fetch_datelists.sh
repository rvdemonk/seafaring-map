#!/bin/bash
# Tier-1 harvest: PRL I-VI + TF I-XI from the Cambridge Core open archive
# (docs/DATA_HUNT.md). Polite: 8s between downloads, browser UA.
set -u
cd "$(dirname "$0")/data/datelists"
UA="Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36"

declare -a LISTS=(
  "PRL_I|06014BEBD4267770EAEB02697F6B7831"
  "PRL_II|7D27BD31642DB778EFFEF3F7D21239BB"
  "PRL_III|43497B7A616BCD1293B35A91814E149C"
  "PRL_IV|B21D5C3EEA542B853D8A4DF8986FACC0"
  "PRL_V|1828DE9DE95243AF5251759FEAFCFBA2"
  "TF_I|D702BB5DE8A77C1D8EE58DF4D8B1E8DA"
  "TF_II|380008D071FA81A6E9784D2C09F99596"
  "TF_III|DDFD0C0D9EDDC0636330E394A46BBB4B"
  "TF_IV|485BA0E4D99FFCB9E7DFF3334DBC1828"
  "TF_V|B76D48C5A993ED99DF9D84B0F84B0821"
  "TF_VI|3C671FDD39D4612A3A5878349A74694C"
  "TF_VII|77C6B3B8B7A1AD9ED8EF77A551FAE402"
  "TF_VIII|C0DBFBD2815A5B3D1882D63D10BDC9D2"
  "TF_IX|FB4B85559264A57189CD2ECE295D945C"
  "TF_X|86C7F595001A256775FE085198251273"
  "TF_XI|AA63821F5EDAD0BF08438E59452E3728"
)
# PRL_VI already on disk (verified earlier)

for entry in "${LISTS[@]}"; do
  name="${entry%%|*}"; id="${entry##*|}"
  [ -s "$name.pdf" ] && { echo "$name: already present"; continue; }
  landing="https://www.cambridge.org/core/journals/radiocarbon/article/x/$id"
  path=$(curl -s -A "$UA" "$landing" |
    grep -oE "/core/services/aop-cambridge-core/content/view/$id/S[0-9]+a\.pdf/[^\"]+" |
    head -1)
  if [ -z "$path" ]; then echo "$name: NO PDF LINK FOUND"; continue; fi
  curl -sL -A "$UA" -o "$name.pdf" "https://www.cambridge.org$path" \
    -w "$name: HTTP %{http_code} %{size_download}B\n"
  file "$name.pdf" | grep -q PDF || echo "$name: NOT A PDF, check manually"
  sleep 8
done
shasum -a 256 *.pdf | tee SHA256SUMS
