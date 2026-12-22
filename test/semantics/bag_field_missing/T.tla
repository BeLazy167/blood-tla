---- MODULE T ----
EXTENDS Integers, Bags, FiniteSets, TLC
VARIABLES net, n
BagAdd(b, x) == IF x \in DOMAIN b THEN [b EXCEPT ![x] = @ + 1] ELSE b @@ (x :> 1)
BagRemove(b, x) == IF x \in DOMAIN b THEN IF b[x] = 1 THEN [y \in DOMAIN b \ {x} |-> b[y]] ELSE [b EXCEPT ![x] = @ - 1] ELSE b
Init == net = EmptyBag /\ n = 0
Next == \/ n < 2 /\ n' = n + 1 /\ net' = BagAdd(net, IF n = 1 THEN [q |-> 1] ELSE [t |-> 1])
        \/ n' = n /\ \E x \in DOMAIN net : x.t = 1 /\ net' = BagRemove(net, x)
====
