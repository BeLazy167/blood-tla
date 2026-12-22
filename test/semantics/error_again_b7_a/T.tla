---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == IF x < 1 THEN x' = x + 1 ELSE x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x
Prop == [](x = 1 => [](x = 1)) /\ ((x = 1) ~> []<>(x = 9))
====
