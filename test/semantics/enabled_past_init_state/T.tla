---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
    Init ==
      LET A == x = 1 IN
        /\ x \in {0,1}
        /\ y = ENABLED (A /\ UNCHANGED <<x, y>>)
    Next == UNCHANGED <<x,y>>
    Inv == y = (x = 1)
====
