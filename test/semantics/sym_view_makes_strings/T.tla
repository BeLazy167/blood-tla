---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLES n, s
Init == n = 0 /\ s = "z"
Next == n < 4 /\ n' = n + 1 /\ s' = (IF n = 3 THEN CHOOSE t \in {ToString(11), ToString(12), ToString(13)} : TRUE ELSE s)
Inv == n < 4 \/ s = "x"
View == <<n, s, ToString(13 - n)>>
====
