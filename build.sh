#!/usr/bin/env bash
# Builds bin/blood-tla. Blood's shipped seed compiler emits LLVM code and clang optimises it.
# Needs bash, curl, sha256sum and clang 18 or newer.
# build.sh OUT PROGRAM builds another program that uses the modules of src, such as test/engine/engine.blood.
# BLOOD is a folder with the seed compiler and its runtime; without it they are downloaded once.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"
OUT=${1:-bin/blood-tla}
CLANG=${CLANG:-clang}
MAIN=src/main.blood
W=build
if [ $# -gt 1 ]; then
  # Blood looks for modules beside the program, so both folders are copied together.
  W=build/$(basename "$2" .blood)
  mkdir -p "$W/src"
  cp src/*.blood "$(dirname "$2")"/*.blood "$W/src/"
  MAIN=$W/src/$(basename "$2")
fi
mkdir -p "$W" "$(dirname "$OUT")"

COMMIT=3ceccbd2d0a57d43bf6d45a197fdc90d553eddf2
fetch() { # name sha256
  [ -f "$BLOOD/$1" ] && return 0
  mkdir -p "$BLOOD"
  curl -fsSL --retry 3 -o "$BLOOD/$1.part" "https://raw.githubusercontent.com/jkindrix/blood/$COMMIT/bootstrap/$1"
  echo "$2  $BLOOD/$1.part" | sha256sum -c - > /dev/null
  chmod +x "$BLOOD/$1.part"
  mv "$BLOOD/$1.part" "$BLOOD/$1"
}
BLOOD=${BLOOD:-$PWD/.cache/blood-$COMMIT}
fetch seed ad7067b6cb3024abcdb5f7c6b1dd121839690b82f2645e1a1051a260145ca822
fetch libblood_runtime_blood.a b46bfbc68f268cec4dd4fd26ea4fe9772cf435adc4cfe4d52c75d0a9ffe91ae0
export BLOOD_RUST_RUNTIME=$BLOOD/libblood_runtime_blood.a

fail() { grep -A7 "$1" "$W/compile.log" | head -80; exit 1; }
"$BLOOD/seed" build "$MAIN" --emit llvm-ir --no-cache --build-dir "$W/obj/" -o "$W/raw.ll" > "$W/compile.log" 2>&1 || {
  # When a module does not parse, the seed names only the module; its check names the line.
  bad=$(sed -nE "s/.*parse error in module '([a-z0-9_]+)'.*/\1/p" "$W/compile.log" | head -1)
  [ -z "$bad" ] || "$BLOOD/seed" check "$(dirname "$MAIN")/$bad.blood" > "$W/compile.log" 2>&1 || true
  fail '^error'
}
# Blood reports a type error in an imported module as a warning and goes on. Some of those
# programs give wrong answers, for example a match on a named constant (E0237).
if grep -q '^warning' "$W/compile.log"; then fail '^warning'; fi

# Blood numbers all definitions, and 4100 is also the number of its own StaleReference. When a function or a static of a large
# program gets that number, its uses go to StaleReference, for which Blood then writes an empty function, and the answers are
# wrong without any message. So the uses get their name back, and any number that still has two names is an error.
mine=$(grep -oE '^(define [^@]*)?@def4100_[A-Za-z0-9_]+' "$W/raw.ll" | sed 's/.*@def4100_//' | grep -vx StaleReference | head -1 || true)
[ -z "$mine" ] || sed -i -E -e '/^define void @def4100_StaleReference\(\) \{ ret void \}$/d' -e "s/@def4100_StaleReference([^A-Za-z0-9_]|$)/@def4100_$mine\1/g" "$W/raw.ll"
twice=$(grep -oE '@def[0-9]+_[A-Za-z0-9_]+' "$W/raw.ll" | sort -u | grep -oE '@def[0-9]+_' | uniq -d)
if [ -n "$twice" ]; then echo "Blood gives these numbers to two definitions, see build.sh:"; echo "$twice"; exit 1; fi

# Blood claims 8-byte alignment on every raw load and store, bytes included. alloca lines keep
# theirs. The debug locations are incomplete, which LLVM reports line by line, so they go too.
sed -E -e '/call void @llvm.dbg.declare/d' -e 's/,? !dbg ![0-9]+//' \
  -e '/^ *(%[^ ]+ = load|store) /s/, align 8/, align 1/g' "$W/raw.ll" > "$W/fixed.ll"
if grep -E '^ *(%[^ ]+ = )?(load|store) .*, align [248]' "$W/fixed.ll"; then echo "a load or store still claims alignment"; exit 1; fi

# Blood never frees a local vector, and push or pop on a field through &mut leaks a copy on every
# call. So our program allocates nothing through Blood's runtime; memory comes from mem.blood. These
# are the only functions outside the program that it may call. None of them allocates memory that
# Blood manages. Every other call fails the build, so a new one is looked at before it is allowed.
ALLOWED="str_len args_count args_get panic blood_panic_div_zero
  blood_get_generation blood_validate_generation blood_perform_ntr blood_stale_reference_panic
  blood_tla_modules mmap mremap memcpy open creat read write _exit getrlimit setrlimit mprotect madvise munmap clock_gettime"
awk -v allowed="$(echo $ALLOWED)" -f tools/runtime_calls.awk "$W/fixed.ll" | sort > "$W/calls.txt"
if [ -s "$W/calls.txt" ]; then echo "calls into Blood's runtime that build.sh does not allow:"; cat "$W/calls.txt"; exit 1; fi

# The CommunityModules go into the program as they are: a line with the name and the length of each, an empty line, and their text.
{ for f in modules/*.tla; do echo "$(basename "$f" .tla) $(wc -c < "$f")"; done; echo; cat modules/*.tla; } > "$W/modules.txt"
sed "s|FILE|$W/modules.txt|" tools/modules.S > "$W/modules.S"
"$CLANG" -c "$W/modules.S" -o "$W/modules.o"

# Static, so the program runs on any Linux and starts 0.4 ms sooner, a fifth of the time of the smallest models.
"$CLANG" -O3 -static -Wno-override-module -x ir "$W/fixed.ll" -x none "$W/modules.o" "$BLOOD_RUST_RUNTIME" \
  -Wl,--allow-multiple-definition -lm -lpthread -ldl -o "$OUT"
echo "built $OUT"
