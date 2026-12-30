# pv.sh <film> <from> <to> : previews in 2 processes
K=$(cd "$(dirname "$0")" && pwd); a=(); b=(); for i in $(seq $2 $3); do [ $((i%2)) = 0 ] && a+=(film-$1-$i) || b+=(film-$1-$i); done
timeout 85 bash $K/preview.sh ${a[@]} & timeout 85 bash $K/preview.sh ${b[@]} & wait
