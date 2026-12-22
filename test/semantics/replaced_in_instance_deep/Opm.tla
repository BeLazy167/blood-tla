---- MODULE Opm ----
EXTENDS Naturals
CONSTANT F(_)
Use(v) == F(v)
Zero == F(0)
Two(G(_), v) == G(F(v))
Plain == 3
====
