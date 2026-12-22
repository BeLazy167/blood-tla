---- MODULE T ----
EXTENDS Integers
VARIABLES x, msgs

Init == x = 0 /\ msgs = {[type |-> "b"]}

Next ==
  /\ x < 2
  /\ x' = x + 1
  /\ msgs' = IF x = 0 THEN msgs \cup {[type |-> "a"]} ELSE msgs \cup {[other |-> 1]}

StepProp == [][x' = x + 1 /\ ~\E m \in msgs' : m.type = "c" /\ FALSE]_<<x, msgs>>
====
