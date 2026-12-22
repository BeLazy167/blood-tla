---- MODULE T ----
\* A constant function that fails for one argument, after it printed for another. The step that needs it comes last.
EXTENDS Naturals, FiniteSets, TLC
VARIABLE x
F == [s \in SUBSET {1, 2} |-> IF PrintT(s) THEN 2 \div (2 - Cardinality(s)) ELSE 0]
Init == x = 0
Next == x' = IF x < 2 THEN F[{i \in {1, 2} : i <= x}] ELSE x
Inv == x \in Nat
====
