---- MODULE T ----
EXTENDS Integers
VARIABLE x
I == INSTANCE Abs WITH x <- (IF x = 2 THEN 0 ELSE x)
Init == x = 0
Next == (x' = (x + 1) % 3) /\ I!Check
====
