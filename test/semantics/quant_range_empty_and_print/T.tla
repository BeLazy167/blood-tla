---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 1
Next == \E k \in 1..3 : k > x /\ x' = k
Inv ==
    /\ (\A i \in 2..1 : i = 99)
    /\ ~(\E i \in 2..1 : TRUE)
    /\ (\E i \in Print("q", 1..3) : i = 2)
    /\ (\A i \in 1..3 : \E j \in 1..3 : i + j <= 6)
====
