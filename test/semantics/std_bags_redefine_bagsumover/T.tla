---- MODULE T ----
EXTENDS Bags
VARIABLE x
BagSumOver == 1
Init == x = 0
Next == UNCHANGED x
Inv == BagSumOver = 1
====
