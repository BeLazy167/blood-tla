---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
CONSTANTS a1, a2, a3
VARIABLES t1, q
A == {a1, a2, a3}
Init == t1 = [a \in A |-> 0] /\ q = <<>>
Next ==
  \/ \E a \in A : t1[a] = 0 /\ (\A x \in A : t1[x] = 0) /\ t1' = [t1 EXCEPT ![a] = 1] /\ UNCHANGED q
  \/ \E a \in A : t1[a] = 0 /\ (\E x \in A : t1[x] = 1) /\ (\A x \in A : t1[x] # 4) /\ t1' = [t1 EXCEPT ![a] = 4] /\ UNCHANGED q
  \/ \E a \in A : Len(q) < 2 /\ q' = Append(q, {a, 1, 2, 3}) /\ UNCHANGED t1
  \/ \E a \in A : q = <<>> /\ q' = [i \in 1..9 |-> {a, 1, 2, 3}] /\ UNCHANGED t1
Sym == Permutations(A)
====
