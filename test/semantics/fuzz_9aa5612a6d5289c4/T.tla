------------------------------- MODULE T -------------------------------

EXTENDS Integers, Sequences, FiniteSets, TLC

VARIABLE
  (*
    @type: Seq((MODEL -> <<Bool, MODEL, Bool>>));
  *)
  var0

VARIABLE
  (*
    @type: Int;
  *)
  var1

VARIABLE
  (*
    @type: Int;
  *)
  step

(*
  @type: (() => Str);
*)
Op2 == "M"

(*
  @type: (() => Bool);
*)
Init ==
  var0
      = (LET (*
        @type: (() => Int);
      *)
      LocalOp26 ==
        (LET (*
          @type: (() => Int);
        *)
        LocalOp27 ==
          IF FALSE
          THEN 1
          ELSE (Append(<<1, 2, 3>>, 1))[(CHOOSE bound28 \in { 1, 2, 3 }: FALSE)]
        IN
        (IF IF FALSE THEN FALSE ELSE FALSE
        THEN 1 - 1
        ELSE [field9 |-> 1, field10 |-> 1]["field10"])
          + 6545530)
          - ([ <<<<1>>>> EXCEPT ![1] = <<1>> ][1][1]
            + Cardinality({ [field12 |->
                  <<
                    <<<<1, "", FALSE>>>>, { [field11 |-> TRUE],
                      [field11 |-> FALSE] }
                  >>][
                "field12"
              ],
              (Head(<<
                <<<<<<1, "1", TRUE>>>>, {[field11 |-> TRUE]}>>, <<
                  <<<<2, "2", FALSE>>>>, {[field11 |-> FALSE]}
                >>, <<<<<<3, "3", TRUE>>>>, {[field11 |-> TRUE]}>>
              >>)),
              <<
                <<<<1, "", FALSE>>>>, { [field11 |-> TRUE], [field11 |-> FALSE] }
              >>,
              <<
                <<<<1, "", FALSE>>>>, { [field11 |-> TRUE], [field11 |-> FALSE] }
              >>,
              <<
                <<<<1, "", FALSE>>>>, { [field11 |-> TRUE], [field11 |-> FALSE] }
              >>,
              <<
                <<<<1, "", FALSE>>>>, { [field11 |-> TRUE], [field11 |-> FALSE] }
              >> }))
          + (LET (*
            @type: ((Bool, { field13: <<<<Str>>>>, field14: Seq(Int), field15: <<<<MODEL, Bool, Int>>, <<MODEL, MODEL>>>> }) => Int);
          *)
          LocalOp31(parameter29, parameter30) ==
            (CHOOSE bound32 \in { 1, 1 }:
              CHOOSE bound33 \in { TRUE, FALSE }: bound33)
              \div Len(<<<<"1">>, <<"2">>, <<"3">>>>[1])
          IN
          LET (*
            @type: (() => Int);
          *)
          LocalOp34 ==
            CHOOSE bound35 \in UNION ({ {1}, {2}, {3} }
              \intersect { {1}, {2}, {3} }):
              { "default_OF_MODEL", "default_OF_MODEL" }
                = (LET (*
                  @type: (({ field16: Seq(Bool), field17: (<<Bool>> -> Str), field18: MODEL }, Str) => MODEL);
                *)
                LocalOp38(parameter36, parameter37) == "default_OF_MODEL"
                IN
                { "value1_OF_MODEL", "value2_OF_MODEL" })
          IN
          CHOOSE bound39 \in { (-1),
            (1 \div 1),
            (CASE FALSE -> 1
              [] FALSE -> 1
              [] FALSE -> 1
              [] FALSE -> 1
              [] FALSE -> 1
              [] FALSE -> 1
              [] OTHER -> 1) }:
            FALSE)
            \div 1
      IN
      Append(<<
        [
          indexedArg40 \in {"value1_OF_MODEL"} |->
            <<TRUE, "value1_OF_MODEL", TRUE>>
        ], [
          indexedArg41 \in {"value2_OF_MODEL"} |->
            <<FALSE, "value2_OF_MODEL", FALSE>>
        ]
      >>, [
        terminalArg42 \in { "value1_OF_MODEL", "value2_OF_MODEL" } |->
          <<FALSE, "default_OF_MODEL", FALSE>>
      ]))
    /\ var1 \in { 1, 2, 3 }
    /\ step = 0

(*
  @type: (() => Bool);
*)
Next ==
  ((step < 5
        /\ FALSE
        /\ var0'
          = SubSeq((LET (*
            @type: (((Int -> { field21: Str }), MODEL, Bool, Set(Bool)) => (Set(Int) -> Bool));
          *)
          LocalOp47(parameter43, parameter44, parameter45, parameter46) ==
            [
              arg48 \in
                { <<
                    [field24 |-> <<"value1_OF_MODEL", {1}>>,
                      field25 |-> [field22 |-> {"1"}, field23 |-> {TRUE}],
                      field26 |-> {1},
                      field27 |-> 1,
                      field28 |-> <<<<"value1_OF_MODEL">>>>], [field24 |->
                        <<"value2_OF_MODEL", {2}>>,
                      field25 |-> [field22 |-> {"2"}, field23 |-> {FALSE}],
                      field26 |-> {2},
                      field27 |-> 2,
                      field28 |-> <<<<"value2_OF_MODEL">>>>], [field24 |->
                        <<"value3_OF_MODEL", {3}>>,
                      field25 |-> [field22 |-> {"3"}, field23 |-> {TRUE}],
                      field26 |-> {3},
                      field27 |-> 3,
                      field28 |-> <<<<"value3_OF_MODEL">>>>]
                  >>[
                    1
                  ][
                    "field26"
                  ],
                  {},
                  ({ var1, 1, var1, 1, var1 }
                    \intersect (IF FALSE THEN { 1, 2, 3 } ELSE { 1, 2, 3 })) } |->
                { [
                    [field29 |-> "", field30 |-> parameter44] EXCEPT
                      !["field29"] = ""
                  ],
                  (LET (*
                    @type: ((Int, Str, <<Bool>>, <<Set(Str)>>, ((<<MODEL, Set(Str)>>, Bool) => Bool), Set(<<Str, MODEL>>), <<(Str -> Bool), Set(Bool)>>, (MODEL -> <<(Bool -> Int)>>)) => Seq(Set(Str)));
                  *)
                  LocalOp57(parameter49, parameter50, parameter51, parameter52, parameter53(_,
                  _), parameter54, parameter55, parameter56) ==
                    <<{"1"}, {"2"}, {"3"}>>
                  IN
                  [field29 |-> "", field30 |-> "default_OF_MODEL"]),
                  (Head(<<
                    [field29 |-> "1", field30 |-> "value1_OF_MODEL"], [field29 |->
                        "2",
                      field30 |-> "value2_OF_MODEL"], [field29 |-> "3",
                      field30 |-> "value3_OF_MODEL"]
                  >>)) }
                  /= { [field30 |-> parameter44, field29 |-> ""],
                    (LET (*@type: (() => Int); *) LocalOp58 == 1 IN
                    [field29 |-> "", field30 |-> "default_OF_MODEL"]) }
            ]
          IN
          [field20 |->
              [
                terminalArg68 \in { 1, 2, 3 } |->
                  <<
                    <<
                      [
                        indexedArg69 \in {"value1_OF_MODEL"} |->
                          <<TRUE, "value1_OF_MODEL", TRUE>>
                      ]
                    >>, <<
                      [
                        indexedArg70 \in {"value2_OF_MODEL"} |->
                          <<FALSE, "value2_OF_MODEL", FALSE>>
                      ]
                    >>
                  >>
              ][
                5
              ][
                var1
              ],
            field19 |->
              {
                (CASE FALSE /\ FALSE /\ FALSE
                    -> <<"value1_OF_MODEL", "value2_OF_MODEL">>[var1]
                  [] 1 > var1
                    -> <<
                      { <<"value1_OF_MODEL">>, <<"value2_OF_MODEL">> }, "", { "1",
                        "2",
                        "3" }, "default_OF_MODEL", <<"1", "2", "3">>
                    >>[
                      4
                    ]
                  [] TRUE -> "default_OF_MODEL"):
                  mapped59 \in {},
                  mapped60 \in
                    (UNION ({ {[ indexedArg61 \in {1} |-> "1" ]},
                      {[ indexedArg62 \in {2} |-> "2" ]},
                      {[ indexedArg63 \in {3} |-> "3" ]} }))
                      \intersect {
                        filtered64 \in
                          { [ indexedArg65 \in {1} |-> "1" ],
                            [ indexedArg66 \in {2} |-> "2" ],
                            [ indexedArg67 \in {3} |-> "3" ] }:
                          FALSE
                      }
              }])[
            "field20"
          ], (Len(<<
            (LET (*
              @type: (() => Int);
            *)
            LocalOp71 ==
              (CASE 1 > var1 -> <<1, 2, 3>>[1] [] ~FALSE -> var1) * (var1 % 1)
            IN
            [ terminalArg72 \in { TRUE, FALSE } |-> "" ]), [
              terminalArg73 \in { TRUE, FALSE } |->
                ""
            ]
          >>)), var1)
        /\ UNCHANGED var1
        /\ step' = step + 1)
      \/ (step < 5
        /\ var1' \in {var1}
        /\ UNCHANGED var0
        /\ step' = step + 1
        /\ ((LET (*
          @type: (() => <<<<Set(Int)>>>>);
        *)
        LocalOp74 ==
          <<
            <<
              [ <<{ 1, 2, 3 }>> EXCEPT ![1] = { 1, 2, 3 } ], [
                terminalArg75 \in { "value1_OF_MODEL", "value2_OF_MODEL" } |->
                  <<{ 1, 2, 3 }>>
              ][
                "default_OF_MODEL"
              ], (Head(<<<<{1}>>, <<{2}>>, <<{3}>>>>)), (CHOOSE bound76 \in { <<
                  {1}
                >>,
                <<{2}>>,
                <<{3}>> }:
                FALSE), (IF FALSE THEN <<{ 1, 2, 3 }>> ELSE <<{ 1, 2, 3 }>>), <<
                { 1, 2, 3 }
              >>
            >>[
              ((1 * var1) \div <<1>>[1])
            ]
          >>
        IN
        Head((CASE (IF FALSE
          THEN [ terminalArg77 \in { <<"1">>, <<"2">>, <<"3">> } |-> FALSE ]
          ELSE [ terminalArg78 \in { <<"1">>, <<"2">>, <<"3">> } |-> FALSE ])[
            (LET (*@type: (() => MODEL); *) LocalOp79 == "default_OF_MODEL" IN
            LET (*@type: (() => Seq(Str)); *) LocalOp80 == <<"1", "2", "3">> IN
            LET (*
              @type: ((Set(Set(MODEL)), Int) => { field33: MODEL, field34: Int });
            *)
            LocalOp83(parameter81, parameter82) ==
              [field33 |-> "default_OF_MODEL", field34 |-> 1]
            IN
            LET (*@type: (() => Bool); *) LocalOp84 == FALSE IN
            LET (*@type: (() => Set(Bool)); *) LocalOp85 == { TRUE, FALSE } IN
            LET (*@type: (() => Seq(Str)); *) LocalOp86 == <<"1", "2", "3">> IN
            <<"1", "2", "3">>)
          ]
            /= <<[field35 |-> "default_OF_MODEL"], <<TRUE, FALSE>>>>[2][5]
            -> Head(<<>>)))))[
          var1
        ]
        /\ [
          (IF [
            [ <<FALSE, "default_OF_MODEL", FALSE>> EXCEPT ![1] = FALSE ] EXCEPT
              ![1] = IF FALSE THEN FALSE ELSE FALSE
          ][
            1
          ]
          THEN Head(<<>>)
          ELSE Head((<<
            <<
              <<1, <<[field36 |-> TRUE], "1">>>>, <<
                2, <<[field36 |-> FALSE], "2">>
              >>, <<3, <<[field36 |-> TRUE], "3">>>>
            >>
          >>[
            1
          ]'))) EXCEPT
            ![1] =
              Len(((Tail(<<
                [field37 |-> [ indexedArg87 \in {1} |-> <<"1">> ]], [field37 |->
                    [ indexedArg88 \in {2} |-> <<"2">> ]], [field37 |->
                    [ indexedArg89 \in {3} |-> <<"3">> ]]
              >>)
                \o <<
                  [field37 |-> [ indexedArg90 \in {1} |-> <<"1">> ]], [field37 |->
                      [ indexedArg91 \in {2} |-> <<"2">> ]], [field37 |->
                      [ indexedArg92 \in {3} |-> <<"3">> ]]
                >>)'))
        ][
          1
        ]
          \in { 1, 2, 3 }
        /\ FALSE
        /\ FALSE
        /\ FALSE
        /\ FALSE))
    \/ UNCHANGED (<<var0, var1, step>>)

(*
  @type: (() => Bool);
*)
Inv ==
  IsFiniteSet({ (FALSE
      \/ (IF {}
        \notin { { "1", "2" }, { "1", "2" }, { "1", "2" }, { "1", "2" } }
      THEN <<
        <<[ indexedArg3 \in {1} |-> <<TRUE>> ]>>, <<
          [ indexedArg4 \in {2} |-> <<FALSE>> ]
        >>, <<[ indexedArg5 \in {3} |-> <<TRUE>> ]>>
      >>[
        var1
      ][
        (-step)
      ]
      ELSE IF [field0 |-> FALSE]["field0"]
      THEN <<[ terminalArg6 \in { 1, 2, 3 } |-> <<FALSE>> ]>>[1]
      ELSE [
        [ terminalArg7 \in { 1, 2, 3 } |-> <<FALSE>> ] EXCEPT
          ![1] = <<FALSE>>
      ])[
        ((LET (*
          @type: (((Bool -> { field1: Str }), MODEL) => Int);
        *)
        LocalOp10(parameter8, parameter9) == var1
        IN
        96)
          - (CHOOSE bound11 \in { var1, step, 1, var1, step, 1 }:
            <<TRUE, FALSE>>[var1]))
      ]
        /= (Tail((SubSeq(<<
          [field2 |-> <<TRUE>>, field3 |-> 1], [field2 |-> <<FALSE>>,
            field3 |-> 2], [field2 |-> <<TRUE>>, field3 |-> 3]
        >>, step, 1))))[
          (Len(<<1, 2, 3>>) + var1)
        ][
          "field2"
        ]),
    ({
      filtered12 \in
        (CHOOSE bound13 \in (CASE FALSE
            -> [
              terminalArg14 \in
                { [field7 |-> {[field8 |-> TRUE]}],
                  [field7 |-> {[field8 |-> FALSE]}] } |->
                { <<{{[field4 |-> "1", field5 |-> TRUE, field6 |-> {1}]}}>>,
                  <<{{[field4 |-> "2", field5 |-> FALSE, field6 |-> {2}]}}>>,
                  <<{{[field4 |-> "3", field5 |-> TRUE, field6 |-> {3}]}}>> }
            ]
          [] OTHER
            -> [
              terminalArg15 \in
                { [field7 |-> {[field8 |-> TRUE]}],
                  [field7 |-> {[field8 |-> FALSE]}] } |->
                { <<{{[field4 |-> "1", field5 |-> TRUE, field6 |-> {1}]}}>>,
                  <<{{[field4 |-> "2", field5 |-> FALSE, field6 |-> {2}]}}>>,
                  <<{{[field4 |-> "3", field5 |-> TRUE, field6 |-> {3}]}}>> }
            ])[
          [
            terminalArg16 \in { <<TRUE>>, <<FALSE>> } |->
              [field7 |-> { [field8 |-> TRUE], [field8 |-> FALSE] }]
          ][
            <<TRUE, FALSE>>
          ]
        ]:
          Head(<<1, 2, 3>>)
            < [
              terminalArg17 \in { <<"value1_OF_MODEL">>, <<"value2_OF_MODEL">> } |->
                var1
            ][
              <<"value1_OF_MODEL", "value2_OF_MODEL">>
            ])[
          var1
        ]:
        <<
          { <<1>>, <<2>>, <<3>> }, [
            terminalArg18 \in { "1", "2", "3" } |->
              [
                terminalArg19 \in
                  { <<"value1_OF_MODEL">>, <<"value2_OF_MODEL">> } |->
                  {1}
              ]
          ], [
            terminalArg20 \in { {"1"}, {"2"}, {"3"} } |->
              "default_OF_MODEL"
          ]
        >>[
          2
        ][
          (Op2)
        ][
          [
            terminalArg21 \in
              { {{[ indexedArg22 \in {"value1_OF_MODEL"} |-> TRUE ]}},
                {{[ indexedArg23 \in {"value2_OF_MODEL"} |-> FALSE ]}} } |->
              <<"value1_OF_MODEL", "value2_OF_MODEL">>
          ][
            { {[ indexedArg24 \in {"value1_OF_MODEL"} |-> TRUE ]},
              {[ indexedArg25 \in {"value2_OF_MODEL"} |-> FALSE ]} }
          ]
        ]
          \subseteq { 1, 2, 3 }
    }
      \subseteq { {[field4 |-> "1", field5 |-> TRUE, field6 |-> {1}]},
        {[field4 |-> "2", field5 |-> FALSE, field6 |-> {2}]},
        {[field4 |-> "3", field5 |-> TRUE, field6 |-> {3}]} }),
    FALSE,
    FALSE,
    FALSE,
    FALSE,
    FALSE })

(*
  @type: (() => Bool);
*)
Fairness == TRUE

(*
  @type: (() => Bool);
*)
Spec == Init /\ []([Next]_(<<var0, var1, step>>)) /\ Fairness

(*
  @type: (() => Bool);
*)
Prop == TRUE

(*
  @type: (() => Bool);
*)
Liveness == Fairness => Prop

================================================================================
