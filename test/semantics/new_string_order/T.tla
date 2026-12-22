---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = ""
Next == \/ x = 1 /\ x' = 2 /\ y' = ToString(<<7>>)
        \/ x = 0 /\ x' = 1 /\ y' = ToString(<<8>>)
        \/ x = 2 /\ x' = 3 /\ y' = CHOOSE s \in {ToString(<<7>>), ToString(<<8>>)} : TRUE
Inv == ~(x = 3 /\ y = ToString(<<8>>))
====
