---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = [<<10>> EXCEPT ![1] =
               LET I(p) == INSTANCE M WITH c <- @ + p
               IN [<<100>> EXCEPT ![1] = I(1)!Op][1]]
Next == x' = x
Inv == PrintT(x)
====
