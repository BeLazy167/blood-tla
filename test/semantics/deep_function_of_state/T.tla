---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLES g, y
Init == g = [i \in 0..3 |-> 0] /\ y = 0
Next == LET s[i \in 0..3] == IF i = 0 THEN g[0] ELSE g[i] + s[i - 1] IN y' = s[3] /\ s[3] < 3 /\ \E i \in 0..3 : g' = [g EXCEPT ![i] = @ + 1]
Inv == y <= 3
====
