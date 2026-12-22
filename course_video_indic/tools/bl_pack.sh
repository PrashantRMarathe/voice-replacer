#!/usr/bin/env bash
# Basic Lean: one mp4 = clean English picture + 21 audio tracks + 21 soft subtitles (English first, default).
set -e
cd "$(dirname "$0")/.."
V=../course_video/out/basic-lean-clean.mp4
D=out/dub
L="en hi ta te mr kn bn ml es fr de ar zh pt id ur ru ja vi sw arz"
declare -A ISO=([en]=eng [hi]=hin [ta]=tam [te]=tel [mr]=mar [kn]=kan [bn]=ben [ml]=mal [es]=spa [fr]=fra [de]=deu [ar]=ara [zh]=zho [pt]=por [id]=ind [ur]=urd [ru]=rus [ja]=jpn [vi]=vie [sw]=swa [arz]=arz)
in=(-i "$V"); map=(-map 0:v); meta=(); n=1; a=0
for l in $L; do in+=(-i "$D/BasicLean_$l.m4a"); map+=(-map $n:a); meta+=(-metadata:s:a:$a language=${ISO[$l]}); n=$((n+1)); a=$((a+1)); done
s=0
for l in $L; do in+=(-i "$D/BasicLean_$l.srt"); map+=(-map $n:s); meta+=(-metadata:s:s:$s language=${ISO[$l]}); n=$((n+1)); s=$((s+1)); done
mkdir -p final/dub
ffmpeg -v error -y "${in[@]}" "${map[@]}" -c:v copy -c:a copy -c:s mov_text "${meta[@]}" \
  -disposition:a 0 -disposition:a:0 default -disposition:s 0 -movflags +faststart final/dub/BasicLean.mp4
ffprobe -v error -show_entries stream=codec_type -of csv=p=0 final/dub/BasicLean.mp4 | sort | uniq -c
cp final/dub/BasicLean.mp4 "G:/My Drive/FFIQ_indic/final/dub/BasicLean.mp4"
echo "packed: final/dub/BasicLean.mp4 + Drive FFIQ_indic/final/dub"
