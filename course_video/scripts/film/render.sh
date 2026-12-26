#!/bin/bash
# Build a film lesson. Run it from course_video/ (in the background: it takes a while).
#   bash scripts/film/render.sh <id> all                 everything below, in order
#   bash scripts/film/render.sh <id> bundle              build the scenes once
#   bash scripts/film/render.sh <id> sound               list every sound, mix voice + music + effects, bring to -14 LUFS
#   bash scripts/film/render.sh <id> picture             the picture, muted, in small pieces; run it again after a crash: finished pieces are kept
#   bash scripts/film/render.sh <id> join                picture + sound -> out/<Comp>.mp4 ; clean picture -> out/<id>/picture.mp4
#   bash scripts/film/render.sh <id> check               scripts/film/qc.py
#   bash scripts/film/render.sh <id> patch 10:47 p07      after a small fix in a scene: render only the pieces with these moments or pages, join, check
# Settings: WORKERS=4 pieces at a time (2 if the PC is busy or weak), GL=angle (graphics chip; on Linux without one: GL=swangle), PIECE=frames in a piece (3000; short films: a quarter).
set -e
cd "$(dirname "$0")/../.."
ID=$1; STEP=$2; shift 2 || { sed -n '2,11p' "$0"; exit 1; }
cfg() { node -p "const c=require('./src/lessons/$ID/film.json'); $1"; }
COMP=$(cfg c.comp); ENTRY=$(cfg "c.entry||''"); DATA=$(cfg "c.data||c.id"); O=out/$ID; B=$O/bundle; P=$O/pieces; W=${WORKERS:-4}; GL=${GL:-angle}
NODE="node --disable-warning=MODULE_TYPELESS_PACKAGE_JSON"
total() { node -p "require('./$O/plan.json').total"; }
size() { [ -n "$PIECE" ] && { echo $PIECE; return; }; local T=$(total); [ $T -lt 12000 ] && echo $(((T+3)/4)) || echo 3000; }
count() { ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 "$1" 2>/dev/null | tr -d ',\r'; }
name() { printf '%s/piece_%06d_%06d.mp4' $P $1 $2; }
own_tmp() { mkdir -p $O/tmp$1; export TMP="$PWD/$O/tmp$1" TEMP="$PWD/$O/tmp$1"; }   # parallel renders must not share a temp folder
all_ok() { local bad=0; for x in "$@"; do wait $x || bad=1; done; return $bad; }

bundle() {
  mkdir -p $O; rm -rf $B
  # a new computer: fetch the browser that draws the pictures once, before parallel parts all try to
  npx remotion browser ensure > $O/browser.log 2>&1 || { tail -n 5 $O/browser.log; echo "NO BROWSER: internet connection?"; exit 1; }
  npx remotion bundle $ENTRY --out-dir=$B > $O/bundle.log 2>&1 || { tail -n 5 $O/bundle.log; exit 1; }; echo "bundle ok $(date +%T)"
}

sound() {
  local T=$(total) p=(); rm -f $O/sounds_*.json
  for i in 0 1 2 3; do (own_tmp s$i; node scripts/list_sounds.mjs $B $COMP $O/sounds_$i.json $((4207+i*10)) 20 $((T*i/4))-$((T*(i+1)/4-1)) > $O/sounds_$i.log 2>&1) & p+=($!); done
  all_ok "${p[@]}" || { for i in 0 1 2 3; do tail -n 6 $O/sounds_$i.log; done; echo "THE SOUND LIST FAILED (see above)"; exit 1; }
  python narration/film.py $ID mix & a=$!; python narration/film.py $ID mix --bed & b=$!; all_ok $a $b
  python narration/film.py $ID master; echo "sound ok $(date +%T)"
}

piece() { # first last port
  local f=$(name $1 $2) want=$(($2-$1+1)); [ "$(count $f)" = "$want" ] && return 0
  for try in 1 2 3; do
    npx remotion render $B $COMP $f --frames=$1-$2 --concurrency=2 --muted --video-bitrate=8M --port=$(($3+try)) --timeout=120000 --gl=$GL > $f.log 2>&1 || true
    [ "$(count $f)" = "$want" ] && { rm -f $f.log; echo "piece $1-$2 ok $(date +%T)"; return 0; }; echo "piece $1-$2 try $try failed $(date +%T)"
  done; tail -n 5 $f.log; return 1
}
picture() {
  local T=$(total) N=$(size) p=(); local now="$(md5sum < src/lessons/$DATA/timings.json) $N"; mkdir -p $P
  # another voice timing moves every frame, another size moves every cut: pieces made before are useless
  [ "$(cat $P/timing.txt 2>/dev/null)" = "$now" ] || { rm -f $P/piece_*; echo "$now" > $P/timing.txt; }
  local n=$(((T+N-1)/N))
  for ((w=0; w<W; w++)); do (own_tmp p$w; for ((i=w; i<n; i+=W)); do a=$((i*N)); z=$((a+N-1)); [ $z -ge $T ] && z=$((T-1)); piece $a $z $((3907+w*10)) || exit 1; done) & p+=($!); done
  all_ok "${p[@]}" || { echo "A PIECE FAILED: run the same command again"; exit 1; }; echo "picture ok $(date +%T)"
}
join() {
  local T=$(total) N=$(size) a z; : > $P/list.txt
  for ((a=0; a<T; a+=N)); do z=$((a+N-1)); [ $z -ge $T ] && z=$((T-1)); echo "file '$(basename $(name $a $z))'" >> $P/list.txt; done
  ffmpeg -v error -y -f concat -safe 0 -i $P/list.txt -map 0:v -c copy $O/picture.mp4
  [ "$(count $O/picture.mp4)" = "$T" ] || { echo "frames $(count $O/picture.mp4), planned $T"; exit 1; }
  ffmpeg -v error -y -i $O/picture.mp4 -i $O/sound_master.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart out/$COMP.mp4
  $NODE scripts/film/srt.mjs $ID; echo "joined: out/$COMP.mp4, $T frames $(date +%T)"
}
check() { python scripts/film/qc.py $ID; }
patch() {
  local N=$(size)
  local n=(); for t in "$@"; do   # a page name = every piece this page is in
    [[ $t == *:* || $t =~ ^[0-9]+$ ]] && n+=($t) || n+=($(node -p "const b=require('./$O/plan.json').blocks.find(b=>b.key==='$t'); if(!b) throw 'no page $t'; const r=[]; for(let f=Math.floor(b.start/$N)*$N; f<b.start+b.dur; f+=$N) r.push(Math.max(f,b.start)); r.join(' ')")); done
  for t in "${n[@]}"; do f=$(echo $t | awk -F: '{print NF==2 ? int(($1*60+$2)*30) : int($1)}'); a=$((f/N*N)); echo "$t = frame $f"; rm -f $P/piece_$(printf %06d $a)_*.mp4; done
  bundle; picture; join; check
}
case $STEP in
  all) $NODE scripts/film/plan.mjs $ID; bundle; sound; picture; join; check ;;
  bundle|sound|picture|join|check) $STEP ;;
  patch) patch "$@" ;;
  *) sed -n '2,11p' "$0"; exit 1 ;;
esac
