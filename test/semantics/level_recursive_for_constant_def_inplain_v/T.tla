---- MODULE T ----
EXTENDS Integers
VARIABLES x
F == INSTANCE M WITH v <- x
Init == x = 0
Next == x' = F!K!S % 3
====
