---- MODULE Low ----
EXTENDS Integers
VARIABLE c
P == []<>(c = 0)
R == [][c' = 1 - c]_c
====
