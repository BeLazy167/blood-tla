---- MODULE T ----
EXTENDS Naturals, Sequences, TLC
VARIABLE x
f == LET I(q) == INSTANCE M WITH c <- (lab:: q + 1) IN I(2)!Op
Init == x = f
Next == x' = x
====
