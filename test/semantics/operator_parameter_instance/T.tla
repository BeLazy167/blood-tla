---- MODULE T ----
EXTENDS Integers, TLC
VARIABLE x
Init == x = 0

     I(Op(_)) == INSTANCE Part WITH F <- Op
     Next == x' = I(LAMBDA z: z + 1)!Apply(x) % 3
     Inv == x \in 0..2
====
