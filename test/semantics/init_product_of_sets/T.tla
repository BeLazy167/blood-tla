---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE t
Init == t \in (1..9) \X {"a", "b"} \X BOOLEAN \X {3, 5, 9}
Next == t' = [t EXCEPT ![3] = ~@]
Spec == Init /\ [][Next]_t
P == [][t'[1] = t[1]]_t
Q == [](t # <<8, "b", FALSE, 9>>)
====
