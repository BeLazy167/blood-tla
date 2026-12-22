---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLES x, s
Init == x \in {0, 1} /\ s = ("p" \o ToString(x))
Next == x' = x /\ s' = s
Inv == LET q == "q" \o "0" IN (x = 0 => PrintT(q)) /\ (x = 1 => (CHOOSE z \in {s, q} : TRUE) = q)
====
