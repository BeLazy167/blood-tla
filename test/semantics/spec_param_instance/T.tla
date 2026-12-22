---- MODULE T ----
VARIABLE x
I(k) == INSTANCE M WITH k <- k, a <- x
Spec == I(0)!Spec
====
