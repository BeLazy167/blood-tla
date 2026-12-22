---- MODULE T ----
EXTENDS Bags
MyBag == [a |-> 1]
I == INSTANCE M
VARIABLE x
Init == x = I!B
Next == UNCHANGED x
Inv == x = [a |-> 1]
====
