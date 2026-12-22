---- MODULE Low ----
EXTENDS Integers
VARIABLE c
N == c' = 1 - c
S == c = 0 /\ [][N]_c /\ WF_c(N)
====
