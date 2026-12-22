---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS a1, a2, a3, b1, b2
VARIABLES f1, f3, g, rel
A == {a1, a2, a3}
B == {b1, b2}
Init == f1 = [a \in A |-> {}] /\ f3 = [a \in A |-> 0] /\ g = [b \in B |-> 0] /\ rel = [a \in A |-> b1]
Next ==
  \/ \E a \in A : f1[a] = {} /\ (\A x \in A : f1[x] = {}) /\ f1' = [f1 EXCEPT ![a] = 1..59] /\ UNCHANGED <<f3, g, rel>>
  \/ \E a \in A : f3[a] = 0 /\ (\A x \in A : f3[x] = 0) /\ f3' = [f3 EXCEPT ![a] = 1] /\ UNCHANGED <<f1, g, rel>>
  \/ \E a \in A : f3[a] = 0 /\ (\E x \in A : f3[x] = 1) /\ (\A x \in A : f3[x] # 2) /\ f3' = [f3 EXCEPT ![a] = 2] /\ UNCHANGED <<f1, g, rel>>
  \/ \E b \in B : g[b] = 0 /\ g' = [g EXCEPT ![b] = 1] /\ UNCHANGED <<f1, f3, rel>>
  \/ \E a \in A, b \in B : rel[a] # b /\ rel' = [rel EXCEPT ![a] = b] /\ UNCHANGED <<f1, f3, g>>
Sym == Permutations(A) \cup Permutations(B)
====
