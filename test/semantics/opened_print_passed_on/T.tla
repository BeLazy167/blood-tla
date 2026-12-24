---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Z == INSTANCE M WITH c <- Print("top", x), u <- x
Inv == /\ Z!Op(1) = 0
       /\ Z!Op2(1) = 0
       /\ Z!Op0 = 0
       /\ (LET Y == INSTANCE M WITH c <- Print("Op(1)", x), u <- x IN Y!Op(1) = 0)
       /\ (LET Y == INSTANCE M WITH c <- Print("Op2(1)", x), u <- x IN Y!Op2(1) = 0)
       /\ (LET Y == INSTANCE M WITH c <- Print("Op0", x), u <- x IN Y!Op0 = 0)
Init == x = 0
Next == x' = x
====
