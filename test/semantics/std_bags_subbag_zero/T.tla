---- MODULE T ----
EXTENDS Bags
VARIABLE x

Init == x = 0
Next == UNCHANGED x
Inv == SubBag([a |-> 0]) = {EmptyBag}
====
