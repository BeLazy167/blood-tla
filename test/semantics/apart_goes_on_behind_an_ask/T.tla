---- MODULE T ----
\* A level of 90 states. In two of them an EXCEPT names an argument outside the domain, which changes nothing, and the code leaves that
\* to the evaluator. The condition holds there as well.
\* The states between and behind them stay with generated code.
EXTENDS Integers
VARIABLES x, y
vars == <<x, y>>
Init == x = 0 /\ y = 0
Next == (x = 0 /\ x' \in 1..90 /\ y' = 0) \/ (x > 0 /\ y < 2 /\ y' = y + 1 /\ x' = x)
Good == y' > y /\ [<<y, 2, 3>> EXCEPT ![IF x \in {5, 60} THEN 4 ELSE 1] = 7][2] = 2
Spec == Init /\ [][Next]_vars
Ends == []<><<Good>>_vars \/ []<>(y = 2)
====
