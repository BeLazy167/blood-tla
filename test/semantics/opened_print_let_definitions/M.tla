---- MODULE M ----
EXTENDS Integers, TLC
VARIABLES c, u
K(p) == INSTANCE N WITH c <- c, d <- c
H == INSTANCE N WITH c <- c, d <- c
Val == c
Fun[i \in 0..2] == c
Op(p) == K(2)!V + c
Op2(p) == H!V + K(p)!V
Op0 == H!V + H!V + c
====
