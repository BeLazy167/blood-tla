---- MODULE T ----
EXTENDS Integers, Bags, FiniteSets, TLC
VARIABLES net
BagAdd(b, x) == IF x \in DOMAIN b THEN [b EXCEPT ![x] = @ + 1] ELSE b @@ (x :> 1)
BagRemove(b, x) == IF x \in DOMAIN b THEN IF b[x] = 1 THEN [y \in DOMAIN b \ {x} |-> b[y]] ELSE [b EXCEPT ![x] = @ - 1] ELSE b
Init == net = [i \in 1..2 |-> IF i = 1 THEN SetToBag({"t"}) ELSE EmptyBag]
Move(i, j) == \E x \in DOMAIN net[i] : net' = [net EXCEPT ![i] = BagRemove(@, x), ![j] = BagAdd(@, x)]
Next == \/ \E i, j \in 1..2 : i # j /\ Move(i, j)
        \/ CopiesIn("p", net[1]) < 2 /\ net' = [net EXCEPT ![1] = BagAdd(@, "p")]
Inv == BagCardinality(net[1]) + BagCardinality(net[2]) < 4
====
