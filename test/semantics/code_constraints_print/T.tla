---- MODULE T ----
EXTENDS Integers, TLC
VARIABLES x, y
Init == x = 0 /\ y = 0
Next == x < 4 /\ x' = x + 1 /\ y' = y
Step == PrintT(<<"step", x>>) /\ x' # 3
Limit == PrintT(<<"limit", x>>) /\ x # 2
====
