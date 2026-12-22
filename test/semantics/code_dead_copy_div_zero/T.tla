---- MODULE T ----
EXTENDS Integers
VARIABLES x, msgs

Init == x = 0 /\ msgs = {[v |-> 1, d |-> 2]}

Next ==
  \/ /\ x = 0
     /\ x' = 1
     /\ msgs' = msgs \cup {[v |-> 1, d |-> 0]}
  \/ /\ \E m \in msgs : m.v \div m.d = 9 /\ FALSE /\ x' = 2 /\ UNCHANGED msgs
====
