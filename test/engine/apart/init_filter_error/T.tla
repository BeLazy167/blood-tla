---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
R == [a : 0..12, b : 0..12]
Init == x \in {q \in R : 9 \div (q.a - 6) < 5}
Next == UNCHANGED x
Spec == Init /\ [][Next]_x
====
