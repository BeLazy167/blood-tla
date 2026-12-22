---- MODULE T ----
EXTENDS Integers, Sequences
VARIABLES q, n
RECURSIVE Sum(_)
Sum(S) == IF S = {} THEN 0 ELSE LET x == CHOOSE x \in S : TRUE IN x + Sum(S \ {x})
RECURSIVE Down(_, _)
Down(k, a) == IF k <= 0 THEN Sum({a, k + 3}) ELSE Down(k - 1, a + k)
Init == q = <<>> /\ n = 0
Next == \/ Len(q) < 3 /\ q' = Append(q, n % 2) /\ n' = Down(Len(q), n) % 7
        \/ Len(q) > 0 /\ q' = Tail(q) /\ n' = Sum({n, Len(q), q[1] + 4}) % 7
Inv == n # 6 \/ Len(q) < 3
====
