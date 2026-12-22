---- MODULE T ----
EXTENDS Integers, Sequences, FiniteSets, TLC
VARIABLE v
Init == v \in {[a |-> 1, b |-> 2], ("a" :> 1 @@ "b" :> 2), [s \in {"b", "a"} |-> IF s = "a" THEN 1 ELSE 2]}
Next == v' = v
====
