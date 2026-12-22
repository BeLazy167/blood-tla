---- MODULE T ----
EXTENDS Integers, Bags
CONSTANT m1
VARIABLES g, b
RECURSIVE In(_, _)
In(all, k) == IF k <= 0 THEN \E i \in {1, 2} : BagIn("a", [j \in {1, 2} |-> IF j = 1 THEN g' ELSE g][i]) ELSE In(all, k - 1)
Now == In(SUBSET {m1}, 2)
Init == g = EmptyBag /\ b = FALSE
Next == g' \in {EmptyBag, SetToBag({"a"}), SetToBag({"b"}), SetToBag({"a", "c"})} /\ b' = Now
After == Now
Inv == b => TRUE
====
