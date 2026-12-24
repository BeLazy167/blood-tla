---- MODULE Abs ----
\* An operator that uses itself reads a', which is a variable of its own in the ENABLED. Its value is not that of x' % 2.
EXTENDS Integers, Sequences
VARIABLES a, b
RECURSIVE Down(_, _)
Down(n, v) == IF n <= 0 THEN v ELSE Down(n - 1, v)
RECURSIVE Own(_)
Own(n) == IF n <= 0 THEN a' ELSE Own(n - 1)
RECURSIVE Sum(_, _)
Sum(s, n) == IF n = 0 THEN 0 ELSE s[n] + Sum(s, n - 1)
P == [][ENABLED (a' = 7 /\ Own(b[1]) = 7)]_b
====
