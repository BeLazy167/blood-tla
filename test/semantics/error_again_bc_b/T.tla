---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == IF x < 2 THEN x' \in {x + 1, 0} ELSE x' = (CASE FALSE -> 1)
Spec == Init /\ [][Next]_x
Prop == [](x = 1 => (<>[]<>(x = 9) \/ [](x = 9)))
====
