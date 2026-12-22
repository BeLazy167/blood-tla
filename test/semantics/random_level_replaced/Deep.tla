---- MODULE Deep ----
EXTENDS Integers
VARIABLE z
N == INSTANCE Leaf WITH u <- z, k <- 1
M(a) == INSTANCE Leaf WITH u <- z, k <- a
Dv == N!Lv + M(2)!Lv
====
