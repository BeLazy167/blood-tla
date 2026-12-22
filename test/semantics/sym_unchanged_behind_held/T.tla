---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
CONSTANTS P, a, b, c, A_1, A_2
Sym == Permutations(P)
VARIABLES q, n, m
Pairs == P \X (1..4)
Init == q = <<>> /\ n = 0 /\ m = "x"
Next == \/ \E x \in Pairs : Len(q) < 2 /\ q' = Append(q, {x}) /\ UNCHANGED <<n, m>>
        \/ n' = (n + 1) % 3 /\ m' = (IF n = 1 THEN "y" ELSE "x") /\ q' = q
====
