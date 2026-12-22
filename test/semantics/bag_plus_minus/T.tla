---- MODULE T ----
EXTENDS Integers, Bags, FiniteSets, TLC
VARIABLES b
Init == b = EmptyBag
Next == \/ BagCardinality(b) < 4 /\ \E x \in 1..2 : b' = b (+) SetToBag({x})
        \/ b' = b (-) SetToBag({1})
Inv == BagIn(2, b) => CopiesIn(2, b) < 4
====
