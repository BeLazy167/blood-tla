---- MODULE T ----
CONSTANT c
VARIABLE x
G(H(_)) == H(c)
F(H(_)) == G(LAMBDA z : x')
Bad == F(LAMBDA z : z')
Init == x = 0
Next == x' = x
====
