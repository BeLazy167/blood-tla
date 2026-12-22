---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0
Next == UNCHANGED x

     Bad == \A a \in {[]TRUE}: TRUE
====
