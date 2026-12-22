---- MODULE T ----
EXTENDS Integers
VARIABLES x, msgs

Msgs == [type : {"a", "b", "c"}, v : 1..2] \cup {[other |-> 1]}

Init == x = 0 /\ msgs = {[type |-> "b", v |-> 1]}

Next ==
  \/ /\ x = 0
     /\ x' = 1
     /\ msgs' = msgs \cup {[other |-> 1]}
  \/ /\ \E m \in msgs : m.type = "a" /\ FALSE /\ x' = 2 /\ UNCHANGED msgs
====
