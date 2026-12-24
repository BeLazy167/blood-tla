---- MODULE T ----
VARIABLE x
Bar(G(_), a) == LET I == INSTANCE M WITH F <- G, c <- a IN 1
Bad == Bar(LAMBDA z : z', x')
Init == x = 0
Next == x' = x
====
