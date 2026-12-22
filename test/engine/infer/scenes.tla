---- MODULE scenes ----
\* What a name was found to stand for in one branch does not hold in the other one, and what it stood for before a
\* guard is wider than what it stands for behind it.
EXTENDS Naturals
VARIABLES x, low, high, two
Init == x = 0 /\ low = 0 /\ high = 0 /\ two = 1
Next == LET y == x + 0
            z == y + 1
        IN /\ x' = (y + 1) % 8
           /\ high' = IF x < 2 THEN z ELSE 0
           /\ low' = IF y < 4 THEN z ELSE 0
           /\ \/ x < 3 /\ two' = 1
              \/ x >= 3 /\ two' \in 2..3
====
