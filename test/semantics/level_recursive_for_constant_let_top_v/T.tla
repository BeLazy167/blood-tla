---- MODULE T ----
EXTENDS Integers
VARIABLES x
R(i) == LET RECURSIVE q(_)
            q(j) == IF j = 0 THEN 1 ELSE q(j - 1) + 1 IN q(i)
K == INSTANCE N WITH e <- R(2), nv <- x
Init == x = 0
Next == x' = K!S % 3
====
