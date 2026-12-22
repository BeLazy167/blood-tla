---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, m
Messages == {[q |-> <<>>], [q |-> <<1>>, n |-> 1], [q |-> <<2, 1>>, k |-> 2]}
Init == x = 0 /\ m = [q |-> <<>>]
Next == \/ x < 3 /\ x' = x + 1 /\ m' \in Messages
        \/ Len(m.q) = 2 /\ x' = Head(m.q) + Len(m.q) /\ m' = m
        \/ m.q # <<>> /\ x' = m.q[Len(m.q)] /\ \E n \in Messages : n.q = Tail(m.q) /\ m' = n
        \/ x \in DOMAIN m.q /\ x' = 0 /\ Append(m.q, 3) # <<1, 3>> /\ UNCHANGED m
====
