---- MODULE Part ----
EXTENDS Integers, FiniteSets, Sequences
CONSTANTS c, cs
VARIABLES v, g
Ap(O(_), a) == O(a)
Th(P(_), a) == P(a)
PI == [i1 \in 0..2 |-> (LET Op2(a3) == (c) % 4 IN Op2(c))][[i4 \in 0..2 |-> v][0 % 3] % 3]
PB == ({e5 \in {} : TRUE} \subseteq (CHOOSE w6 \in SUBSET {0, 1} : TRUE \/ w6 = {0, 1}))
PO(a) == ([g EXCEPT ![0] = @][[i8 \in 0..2 |-> 3][3 % 3] % 3]) % 4
PA == v' = (v + c) % 4
PU == PI + 1
PE == ENABLED PA
PQ(a) == a = v
====
