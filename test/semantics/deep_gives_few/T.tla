---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets
VARIABLES q, s
RECURSIVE Around(_, _)
Around(k, a) == IF k <= 0 THEN {a, a + 1} ELSE {x + k : x \in Around(k - 1, a)} \cup {a}
RECURSIVE Most(_)
Most(S) == IF Cardinality(S) = 1 THEN CHOOSE x \in S : TRUE ELSE LET x == CHOOSE x \in S : \E y \in S : y > x IN Most(S \ {x})
Init == q = <<>> /\ s = {}
Next == \/ Len(q) < 3 /\ q' = Append(q, Most(Around(Len(q), Cardinality(s))) % 5) /\ s' = Around(Len(q), 2)
        \/ Len(q) > 0 /\ q' = Tail(q) /\ s' = {x \in Around(Len(q) % 3, q[1]) : x # 3}
Inv == Cardinality(s) < 4 \/ q # <<1, 4, 0>>
====
