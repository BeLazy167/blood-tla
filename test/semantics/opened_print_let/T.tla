---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x
Go(n) == LET I(k) == INSTANCE M WITH c <- Print(<<"k", k>>, n + x + k)
             J == INSTANCE M WITH c <- Print("j", n + x)
         IN I(1)!Op(0) + I(2)!Op(1) + J!Op(1) + J!Op(2)
Init == x = 0
Next == x < 5 /\ x' = Go(3) % 9
Inv == Go(1) >= 0
====
