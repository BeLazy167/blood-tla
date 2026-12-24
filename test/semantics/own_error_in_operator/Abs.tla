---- MODULE Abs ----
\* The operator that uses itself reads b behind its end in one state, inside the ENABLED only.
EXTENDS Integers, Sequences
VARIABLES a, b
RECURSIVE Down(_, _)
Down(n, v) == IF n <= 0 THEN v ELSE Down(n - 1, v)
RECURSIVE Own(_)
Own(n) == IF n <= 0 THEN a' ELSE Own(n - 1)
RECURSIVE Sum(_, _)
Sum(s, n) == IF n = 0 THEN 0 ELSE s[n] + Sum(s, n - 1)
P == [][ENABLED (a' = 7 /\ Sum(b, IF a = 0 /\ Len(b) = 3 THEN 4 ELSE Len(b)) < 90)]_b
====
