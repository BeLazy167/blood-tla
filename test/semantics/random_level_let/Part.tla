---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == (LET Op1(a2) == (Ap(LAMBDA a3 : (3) % 4, a2)) % 4 IN Ap(LAMBDA a4 : (c) % 4, c))
PB == v > c
PO(a) == (2) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
