---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, q
Init == x = 0 /\ q = <<5>>
Next == \/ x < 3 /\ x' = x + 1 /\ q' = Append(q, 268435454 + x)
        \/ x = 3 /\ x' = 4 /\ q' = Append(Tail(q), 0 - 2147483647)
        \/ x = 4 /\ x' = (IF q[1] < q[2] /\ q[3] - 1 = q[2] /\ q[4] + 2147483647 = 0 THEN 5 ELSE 6) /\ q' = q
Inv == x # 5
====
