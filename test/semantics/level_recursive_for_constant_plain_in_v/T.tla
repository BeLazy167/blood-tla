---- MODULE T ----
EXTENDS Integers
VARIABLES x
F(p) == INSTANCE M WITH v <- x
Init == x = 0
Next == x' = F(1)!K!S % 3
====
