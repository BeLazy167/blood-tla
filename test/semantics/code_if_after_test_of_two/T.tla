---- MODULE T ----
EXTENDS Integers, FiniteSets
CONSTANTS m1, m2, m3
VARIABLES y, p, r
Procs == {m1, m2, m3}
Init == y = 0 /\ p = m1 /\ r = 0
Next == \/ y' = (y + 1) % 5 /\ p' = (IF <<y, p>> \in (0..2) \X Procs THEN p ELSE m2) /\ r' = IF y \in 1..3 /\ r \in 0..2 THEN r + y ELSE y
        \/ y' = (IF p \in Procs /\ y \in 0..3 THEN y ELSE 1) /\ p' = (IF y > 2 /\ p \in {m1, m3} /\ r > 1 THEN p ELSE m3) /\ r' = r
Inv == r < 5 \/ p # m1
====
