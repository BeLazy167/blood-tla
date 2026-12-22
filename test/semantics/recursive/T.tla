---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET e == CHOOSE e \in S : TRUE IN e + Sum(S \ {e})
Fact[n \in 0..6] == IF n = 0 THEN 1 ELSE n * Fact[n - 1]
VARIABLE x
Init == x = 0
Next == x < 6 /\ x' = x + 1
Inv == Sum(0..x) = (x * (x + 1)) \div 2 /\ Fact[x] # 120
====
