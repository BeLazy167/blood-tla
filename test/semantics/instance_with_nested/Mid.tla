---- MODULE Mid ----
EXTENDS Naturals, TLC
CONSTANT p
Inner(b) == INSTANCE Leaf WITH q <- Print(<<"in", b>>, p + b)
Out == Inner(1)!Val + Inner(1)!Val + p
====
