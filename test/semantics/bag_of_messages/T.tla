---- MODULE T ----
EXTENDS Integers, Bags, FiniteSets, TLC
VARIABLES net, n
BagAdd(b, x) == IF x \in DOMAIN b THEN [b EXCEPT ![x] = @ + 1] ELSE b @@ (x :> 1)
BagRemove(b, x) == IF x \in DOMAIN b THEN IF b[x] = 1 THEN [y \in DOMAIN b \ {x} |-> b[y]] ELSE [b EXCEPT ![x] = @ - 1] ELSE b
Init == net = EmptyBag /\ n = 0
Send == n < 4 /\ n' = n + 1 /\ \E x \in {[t |-> "a"], [t |-> "b", v |-> n]} : net' = BagAdd(net, x)
Take == n' = n /\ \E x \in DOMAIN net : x.t = "a" /\ net' = BagRemove(net, x)
Next == Send \/ Take
Inv == BagCardinality(net) < 4
====
