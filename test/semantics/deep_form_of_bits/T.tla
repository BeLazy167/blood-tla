---- MODULE T ----
EXTENDS Integers, FiniteSets
VARIABLES x, r
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET y == CHOOSE y \in S : TRUE IN y + Sum(S \ {y})
RECURSIVE Down(_, _)
Down(n, S) == IF n <= 0 THEN Sum(S) ELSE Down(n - 1, IF n = 2 THEN {y \in 0..4 : y < x} ELSE {n * 100, x})
Init == x = 0 /\ r = 0
Next == x' = (x + 1) % 6 /\ r' = (Down(x % 4, {y \in 0..4 : y > x}) + Sum({x, x + 300})) % 11
Inv == r < 11
====
