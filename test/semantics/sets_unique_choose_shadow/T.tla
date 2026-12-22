---- MODULE T ----
\* Unique-witness CHOOSE must reject a quantifier whose inner predicate differs from the outer one or reads the outer name.
EXTENDS Integers, FiniteSets
VARIABLES Z, x
Init == Z = {{1}, {2, 3}, {4, 5, 6}} /\ x = 0
MaxOr(S, F(_)) == CHOOSE p \in S : F(p) /\ \A q \in S : Cardinality(q) > Cardinality(p) => q = p
Next ==
    /\ x < 2
    /\ x' = x + 1
    /\ \/ /\ x = 0
          /\ Z' = {{(q + 7) % 50 : q \in p} : p \in Z}
       \/ /\ x = 1
          /\ LET a == CHOOSE p \in Z : Cardinality(p) > 1 /\ \A q \in Z : Cardinality(q) > 2 => q = p
                 b == MaxOr(Z, LAMBDA u : Cardinality(u) = 3 \/ MaxOr(Z, LAMBDA v : Cardinality(v) > Cardinality(u)) # u)
             IN Z' = (Z \ {IF a = b THEN a ELSE b}) \cup {{(q + 7) % 50 : q \in a}}
====
