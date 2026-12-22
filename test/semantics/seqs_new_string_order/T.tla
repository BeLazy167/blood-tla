---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y, q
Init == x = 0 /\ y = "" /\ q = <<"b", "a">>
Next == \/ x = 1 /\ x' = 2 /\ y' = Head(q) \o "7" /\ q' = q
        \/ x = 0 /\ x' = 1 /\ y' = Head(q) \o "8" /\ q' = Append(q, "c")
        \/ x = 2 /\ x' = 3 /\ y' = (CHOOSE s \in {Head(q) \o "7", Head(q) \o "8"} : TRUE) /\ q' = q
Inv == ~(x = 3 /\ y = "b8")
====
