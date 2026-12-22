---- MODULE T ----
EXTENDS Integers, Bags, Sequences, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x
Inv == BagOfAll(LAMBDA a : 1, SetToBag({1, 2})) = <<2>>
====
