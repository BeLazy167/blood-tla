---- MODULE Part ----
EXTENDS Integers
CONSTANT c
VARIABLE v
P == v + c
Q(a) == v + c + a
A == v' = c
R == {c + i : i \in {1}}
F[i \in {1}] == c + i
RECURSIVE S(_)
S(n) == IF n = 0 THEN c ELSE S(n - 1)
Sub == LET z == c IN z + v
vs == <<v>>
H(O(_)) == O(c)
Still == UNCHANGED vs
En == ENABLED A
====
