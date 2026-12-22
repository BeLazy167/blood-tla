---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE r
R == [a : 0..12, b : 0..12]
Init == r \in {q \in R : q.a + q.b \in 1..12}
Next == \/ r.a > 0 /\ r.b > 0 /\ r' = [r EXCEPT !.a = @ - 1]
        \/ r.a > 1 /\ r' = [r EXCEPT !.a = @ - 2, !.b = @ + 1]
        \/ r.a + r.b = 1 /\ UNCHANGED r
        \/ r.b > 1 /\ r' = [r EXCEPT !.b = @ - 1]
Spec == Init /\ [][Next]_r /\ WF_r(Next)
P == <>(r.a + r.b = 1)
Q == [][r'.a + r'.b < r.a + r.b]_r
====
