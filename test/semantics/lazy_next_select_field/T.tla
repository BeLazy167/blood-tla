---- MODULE T ----
EXTENDS Integers, FiniteSets, TLC
VARIABLE x
Init == x = 0
Next == x' = (LET f == [i \in {"a","b"} |-> IF i = "a" THEN 1 ELSE 1 \div 0] IN f.a)
====
