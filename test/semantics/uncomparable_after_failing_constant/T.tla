---- MODULE T ----
EXTENDS Integers
VARIABLE x
\* TLC works this constant out before the search. It fails while the members of a set are put in order, which
\* TLC does not report, and nobody uses it
D == {{1}, {s \in SUBSET {1} : 1 \div 0 = 1}}
Init == x = 0
Next == x' = 1
Inv == x = 0 \/ x = "a"
====
