---- MODULE T ----
EXTENDS Integers, Sequences, TLC, FiniteSets
VARIABLE x
Init == x = 0
Next == x' = x
Spec == Init /\ [][Next]_x
V == [first |-> <<1, 2, 3, 4, 5, 6>>, second |-> <<"aaaaaaaa", "bbbbbbbbb", "ccccccccc">>, third |-> {1, 2, 3, 4}]
Inv == x = 1
Prop == <>((Cardinality(<<V>>)) = x)
====
