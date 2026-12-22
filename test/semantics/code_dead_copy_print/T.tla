---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, msgs

Init == x = 0 /\ msgs = {[type |-> "b", v |-> 1]}

Next ==
  \/ /\ x = 0
     /\ x' = 1
     /\ msgs' = msgs \cup {[type |-> "a", v |-> 1]}
  \/ /\ x = 1
     /\ x' = 2
     /\ UNCHANGED msgs
  \/ /\ \E m \in msgs : m.type = "a" /\ PrintT(m) /\ FALSE /\ x' = 2 /\ UNCHANGED msgs
====
