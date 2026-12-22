---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == IF x < 2 THEN x' = x + 1 ELSE x' = <<1>>[2]
Spec == Init /\ [][Next]_x
Prop == (x = 2) ~> []<>(x = 9)
====
