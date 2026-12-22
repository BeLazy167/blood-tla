---- MODULE T ----
EXTENDS Integers
VARIABLE x
Init == x = 0
Next == x' = 1 - x
D(k) == INSTANCE Abs WITH a <- x, K <- k
Spec == D(0)!S
Prop == []<>(x = 1)
====
