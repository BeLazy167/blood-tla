---- MODULE mixtures ----
\* A value that is a number, a set or a sequence only some of the time: the others are left out, not the step.
EXTENDS Naturals, Sequences, FiniteSets
CONSTANT none
VARIABLES k, pair, sum, set, seq, less, size
Init == k = 0 /\ pair = <<none, 1>> /\ sum = 0 /\ set = none /\ seq = none /\ less = FALSE /\ size = 0
Any(s) == s[1 + (k % 2)]
Next == /\ k' = (k + 1) % 4
        /\ pair' = IF k % 2 = 0 THEN <<none, k>> ELSE <<k, none>>
        /\ sum' = IF pair[1 + ((k + 1) % 2)] = none THEN 0 ELSE pair[1 + ((k + 1) % 2)] + 1
        /\ less' = (pair[1 + ((k + 1) % 2)] # none /\ pair[1 + ((k + 1) % 2)] < 2)
        /\ set' = IF set = none THEN {k} ELSE (IF Cardinality(set) > 1 THEN none ELSE set \cup {k})
        /\ size' = IF set = none THEN 0 ELSE Cardinality(set)
        /\ seq' = IF seq = none THEN <<k>> ELSE (IF Len(seq) > 1 THEN none ELSE Append(seq, 1))
====
