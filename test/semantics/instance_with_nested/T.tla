---- MODULE T ----
EXTENDS Naturals, TLC
VARIABLE x
Outer(a) == INSTANCE Mid WITH p <- Print(<<"out", a>>, a * 10)
Init == x = Outer(1)!Out + Outer(2)!Inner(3)!Val
Next == x' = x
====
