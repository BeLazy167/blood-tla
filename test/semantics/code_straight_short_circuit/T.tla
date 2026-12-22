---- MODULE T ----
EXTENDS Integers
VARIABLES x, f

Init == x = 0 /\ f = [i \in 1..3 |-> i]

Next ==
  /\ x < 4
  /\ x' = x + 1
  /\ f' = [i \in 1..3 |->
             CASE \/ i - 1 = 0 \/ f[i - 1] = 0 -> 0
               [] OTHER -> f[i]]
====
