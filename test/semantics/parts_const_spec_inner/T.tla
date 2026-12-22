---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D == INSTANCE Abs WITH a <- x, K <- 0
Spec == D!S
Prop == []<>(x = 1)
====
