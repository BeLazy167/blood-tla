---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == [a |-> [i \in {"one", "two", "three"} |-> <<i, i, i>>], b |-> {<<"xxxxxxxxxxxx", 1>>, <<"yyyyyyyyyyyy", 2>>, <<"zzzzzzzzzzzz", 3>>}]
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
