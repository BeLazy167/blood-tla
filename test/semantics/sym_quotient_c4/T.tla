---- MODULE T ----
EXTENDS Naturals, TLC
CONSTANTS a1, a2, a3, a4, b1, b2
VARIABLES y, fa
A == {a1, a2, a3, a4}
B == {b1, b2}
Rot == (a1 :> a2 @@ a2 :> a3 @@ a3 :> a4 @@ a4 :> a1 @@ b1 :> b2 @@ b2 :> b1)
Id == [x \in A \cup B |-> x]
G == {Rot, Id}
Sym == G
Init == y = b1 /\ fa = [a \in A |-> 0]
Next ==
  \/ \E b \in B : y' = b /\ UNCHANGED fa
  \/ \E a \in A : fa[a] < 2 /\ fa' = [fa EXCEPT ![a] = @ + 1] /\ UNCHANGED y
====
