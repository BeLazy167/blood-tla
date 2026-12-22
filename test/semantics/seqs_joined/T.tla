---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q, p
Init == x = 0 /\ q = <<1>> /\ p = <<2>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = q \o p /\ p' = Append(p, x)
        \/ x = 2 /\ x' = 3 /\ q' = p \o Tail(q) /\ p' = <<>> \o p
====
