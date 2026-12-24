---- MODULE T ----
EXTENDS Integers, TLC, FiniteSets
CONSTANT S
VARIABLES x, y
I(p, q) == INSTANCE M WITH c <- p * 3 + q
Init == x = 0 /\ y = {}
Next == \/ \E p \in 0..2 : x' = (x + p + 1) % 5 /\ y' = y
        \/ \E s \in S : y' = y \cup {s} /\ x' = x
Sym == Permutations(S)
F == I(2, 1)!Op(x) + Cardinality(y) # 77
B == x # 3
P == [][F]_x
====
