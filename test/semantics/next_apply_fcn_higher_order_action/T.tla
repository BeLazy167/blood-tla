---- MODULE T ----
EXTENDS Naturals
VARIABLE x
Run(P(_)) == ([i \in {1} |-> P(i)])[1]
Init == x = 0
Next == Run(LAMBDA a : x' = a)
Inv == x = 0
====
