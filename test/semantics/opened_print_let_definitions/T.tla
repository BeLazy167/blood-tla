---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Inv == /\ (LET Z == INSTANCE M WITH c <- Print("0", x), u <- x IN Z!Val + Z!Val = 0)
       /\ (LET Z == INSTANCE M WITH c <- Print("1", x), u <- x IN Z!Fun[1] + Z!Fun[2] = 0)
       /\ (LET Z == INSTANCE M WITH c <- Print("2", x), u <- x IN Z!Fun[1] + Z!Val = 0)
       /\ (LET Z == INSTANCE M WITH c <- Print("3", x), u <- x IN Z!H!V + Z!H!W = 0)
       /\ (LET Z == INSTANCE M WITH c <- Print("4", x), u <- x IN Z!Op0 + Z!Val = 0)
       /\ (LET Z == INSTANCE M WITH c <- Print("5", x), u <- x IN Z!Op(1) + Z!Fun[0] = 0)
Init == x = 0
Next == x' = x
====
