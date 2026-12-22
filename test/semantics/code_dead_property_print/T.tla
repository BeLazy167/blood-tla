---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, msgs

Init == x = 0 /\ msgs = {[type |-> "b"]}

Next ==
  /\ x < 2
  /\ x' = x + 1
  /\ msgs' = IF x = 0 THEN msgs \cup {[type |-> "a"]} ELSE msgs

StepProp == [][x' = x + 1 /\ ~\E m \in msgs : m.type = "a" /\ PrintT(m) /\ FALSE]_<<x, msgs>>
====
