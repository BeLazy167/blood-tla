---- MODULE Abs ----
\* A name of a LET stands for a', a variable of its own in the ENABLED, and an operator that uses itself gets the name.
EXTENDS Integers, Sequences
VARIABLES a, b
RECURSIVE Down(_, _)
Down(n, v) == IF n <= 0 THEN v ELSE Down(n - 1, v)
RECURSIVE Own(_)
Own(n) == IF n <= 0 THEN a' ELSE Own(n - 1)
RECURSIVE Sum(_, _)
Sum(s, n) == IF n = 0 THEN 0 ELSE s[n] + Sum(s, n - 1)
P == [][ENABLED (a' = 7 /\ LET v == a' + 1 IN Down(Len(b), v) = 8)]_b
====
