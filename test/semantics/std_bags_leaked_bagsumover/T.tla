---- MODULE T ----
EXTENDS Bags
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == BagSumOver([a |-> 1], {"a"}) = 1
====
