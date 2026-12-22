---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES x, y
RECURSIVE Down(_, _)
Down(n, q) == IF n <= 0 THEN Len(q) ELSE Down(n - 1, Append(q, n % 2))
Init == x \in 0..3 /\ y = 0
Next == x' = (x + Down(x, <<>>)) % 5 /\ y' = Down(y, <<1>>) % 3
Inv == Down(x, <<y>>) # 5
====
