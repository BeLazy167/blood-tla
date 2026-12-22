---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0

I == INSTANCE Part WITH c <- 1, y <- x
Next == x' \in {0,1,2}
Replace == x % 2
ReplaceA(a) == 0
Inner == I!Hidden
V == I!Shift(x)
Inv == x = 0
====
