---- MODULE T ----
EXTENDS Integers, FiniteSets, Sequences, TLC
VARIABLE x
Sum(S) == LET RECURSIVE G(_)
                   G(T) == IF T = {} THEN 0 ELSE LET e == CHOOSE e \in T : TRUE IN e + G(T \ {e})
          IN G(S)
F == [n \in {3} |-> Sum(1..x)]
Init == x = 1
Next == x < 3 /\ x' = x + 1
Inv == F[3] = 1
====
