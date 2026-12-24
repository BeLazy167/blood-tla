---- MODULE Abs ----
\* The operator that uses itself reads no variable that is changed, so one table serves the ENABLED and what stands outside of it.
EXTENDS Integers, Sequences
VARIABLES a, b
RECURSIVE Down(_, _)
Down(n, v) == IF n <= 0 THEN v ELSE Down(n - 1, v)
RECURSIVE Own(_)
Own(n) == IF n <= 0 THEN a' ELSE Own(n - 1)
RECURSIVE Sum(_, _)
Sum(s, n) == IF n = 0 THEN 0 ELSE s[n] + Sum(s, n - 1)
P == [][ENABLED (a' = 7 /\ Sum(b, Len(b)) < 90) /\ Sum(b, Len(b)) < 90]_b
====
