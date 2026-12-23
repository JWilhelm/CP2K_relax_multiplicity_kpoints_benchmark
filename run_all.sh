#!/bin/bash
# Run all inputs of runs.txt (or of the list file $4) with one CP2K binary, <jobs> single-rank runs at the same time.
# Usage: run_all.sh <cp2k.psmp> <output folder> <jobs> [list file]
# The variable INPUTS names another input folder (default: inputs).
# Finished outputs are kept, a rerun only does the missing ones.
BIN=$1; OUT=$2; JOBS=$3; HERE=$(cd "$(dirname "$0")" && pwd); LIST=${4:-$HERE/runs.txt}
mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMPI_MCA_pml=ob1 OMPI_MCA_btl=self,sm
one() {
  name=$1; ranks=$2; out=$OUT/$name.out
  grep -q "PROGRAM ENDED AT\|ABORT" "$out" 2>/dev/null && return
  work=$(mktemp -d "$OUT/work_XXXXXX"); cd "$work" || return
  nice -n 10 mpirun --bind-to none -n "$ranks" "$BIN" -i "$HERE/${INPUTS:-inputs}/$name.inp" -o "$out" > stdout.txt 2>&1
  code=$?; [ $code -ne 0 ] && { cp stdout.txt "$OUT/$name.stderr"; echo "$name exit code $code" >> "$OUT/failed.txt"; }
  cd "$OUT" && rm -rf "$work"
}
export -f one; export BIN OUT HERE INPUTS
xargs -a "$LIST" -P "$JOBS" -L 1 bash -c 'one "$0" "$1"'
echo finished
