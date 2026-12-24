---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
CONSTANT K
Dbl(a) == 1
I(p) == INSTANCE M1 WITH c <- Print(<<"Ic", p>>, 1), u <- Print(1, 1), F <- Dbl
Init == x = 0 /\ y = 0
Next == \E p \in {0, 2} : LET q == x + y * 1 IN x' = q % 4 /\ y' = 1
Inv == x + I(1)!L!Ap(LAMBDA z83 : z83, K) # 14
====
