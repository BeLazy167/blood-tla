---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLES n, s
Init == n = 0 /\ s = "z"
Next == n < 4 /\ n' = n + 1 /\ s' = (IF n = 3 THEN CHOOSE t \in {"u" \o "1", "v" \o "1", "w" \o "1"} : TRUE ELSE s)
Inv == n < 4 \/ s = "x"
View == <<n, s, (IF n < 3 THEN <<"w", "v", "u">>[n + 1] ELSE "t") \o "1">>
====
