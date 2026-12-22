---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x' = x + 1 /\ y' = IF x = 0 THEN 1 ELSE {1, "a"}
Inv == y # 9 \/ 1 \div 0 = 1
C == y # 8 \/ 1 \div 0 = 1
Al == [p |-> x', q |-> y]
====
