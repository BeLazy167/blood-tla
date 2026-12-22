---- MODULE T ----
EXTENDS Integers, Bags, TLC
VARIABLES x, z
Holds(b) == BagIn("a", b) /\ b \sqsubseteq SetToBag({"a", "c"})
Now == IF x = 1 THEN SetToBag({"a"}) ELSE SetToBag({"b"})
In == BagIn("a", Now)
Init == x = 0 /\ z = <<FALSE, 0>>
Next == x' = (x + 1) % 3 /\ (z' = <<In, x>> \/ (In /\ z' = <<TRUE, 7>>) \/ (~In /\ z' = <<FALSE, 8>>))
Inv == z # <<TRUE, 7>>
====
