# Prints "caller calls callee" for every function outside an LLVM module that the program can reach
# from blood_main and that is not in the list "allowed". A function counts as reached when reached
# code or data names it, so closures, generic copies and function pointers are covered. The start-up
# code that Blood adds to every program does not count, and neither does the text of a string.
function names(line,   n) {
  while (match(line, /@("[^"]*"|[A-Za-z0-9_.$]+)/)) {
    n = substr(line, RSTART + 1, RLENGTH - 1); gsub(/"/, "", n)
    line = substr(line, RSTART + RLENGTH)
    if (owner == "") owner = n
    else uses[owner] = uses[owner] " " n
  }
}
/^define/  { owner = ""; names($0); own[owner] = 1; next }
/^declare/ { owner = ""; names($0); outside[owner] = 1; owner = ""; next }
/^@/       { gsub(/ c"[^"]*"/, ""); owner = ""; names($0); own[owner] = 1; owner = ""; next }
/^}/       { owner = ""; next }
owner != "" { names($0) }
END {
  n = split(allowed, a); for (i = 1; i <= n; i++) ok[a[i]] = 1
  if (!("blood_main" in own)) { print "no blood_main found"; exit }
  queue[1] = "blood_main"; seen["blood_main"] = 1; last = 1
  for (i = 1; i <= last; i++) {
    n = split(uses[queue[i]], a)
    for (j = 1; j <= n; j++) {
      f = a[j]
      if (!(f in own)) { if (!(f in ok) && f !~ /^llvm\./ && !((queue[i], f) in told)) { told[queue[i], f] = 1; print queue[i] " calls " f } }
      else if (!(f in seen)) { seen[f] = 1; queue[++last] = f }
    }
  }
}
