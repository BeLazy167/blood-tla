------------------------------- MODULE T -------------------------------

EXTENDS Integers, Sequences, FiniteSets, TLC

VARIABLE
  (*
    @type: { field0: <<<<Bool, Bool, Str, Int>>>>, field1: Bool };
  *)
  var0

VARIABLE
  (*
    @type: Str;
  *)
  var1

VARIABLE
  (*
    @type: { field2: <<(MODEL -> Str), MODEL>> };
  *)
  var2

VARIABLE
  (*
    @type: Int;
  *)
  step

(*
  @type: (() => Bool);
*)
Init ==
  var0
      \in {(LET (*
        @type: (() => { field0: <<<<Bool, Bool, Str, Int>>>>, field1: Bool });
      *)
      LocalOp3 ==
        (Head((SubSeq(<<
          <<<<"default_OF_MODEL", 1>>>>, <<
            [
              indexedArg4 \in {{[field3 |-> TRUE]}} |->
                [field0 |-> <<<<TRUE, TRUE, "1", 1>>>>, field1 |-> TRUE]
            ], [
              indexedArg5 \in {{[field3 |-> FALSE]}} |->
                [field0 |-> <<<<FALSE, FALSE, "2", 2>>>>, field1 |-> FALSE]
            ], [
              indexedArg6 \in {{[field3 |-> TRUE]}} |->
                [field0 |-> <<<<TRUE, TRUE, "3", 3>>>>, field1 |-> TRUE]
            ]
          >>
        >>[
          2
        ], (-(1 ^ 1 % (1 + 1))), ((LET (*
          @type: (() => Int);
        *)
        LocalOp7 == CHOOSE bound8 \in { 1, 2, 3 }: FALSE
        IN
        [field4 |-> 1]["field4"])
          ^ (0
            * [
              terminalArg9 \in { <<"value1_OF_MODEL">>, <<"value2_OF_MODEL">> } |->
                1
            ][
              <<"value1_OF_MODEL", "value2_OF_MODEL">>
            ]))))))[
          (IF (Head(<<
            [ indexedArg10 \in {"value1_OF_MODEL"} |-> <<TRUE>> ], [
              indexedArg11 \in {"value2_OF_MODEL"} |->
                <<FALSE>>
            ]
          >>))[
            (LET (*
              @type: ((MODEL) => Bool);
            *)
            LocalOp13(parameter12) == FALSE
            IN
            LET (*
              @type: ((Int) => (Int -> Seq(Int)));
            *)
            LocalOp15(parameter14) ==
              [ terminalArg16 \in { 1, 2, 3 } |-> <<1, 2, 3>> ]
            IN
            "default_OF_MODEL")
          ][
            (CHOOSE bound17 \in { <<1>>, <<2>>, <<3>> }: FALSE)[
              (CHOOSE bound18 \in { 1, 2, 3 }: FALSE)
            ]
          ]
          THEN [
            [
              [
                [
                  <<
                    [
                      indexedArg26 \in
                        {[field6 |->
                            [field7 |-> [field8 |-> TRUE],
                              field9 |-> "value1_OF_MODEL"],
                          field10 |->
                            [ indexedArg27 \in {1} |-> "value1_OF_MODEL" ]]} |->
                        <<
                          {[field3 |-> TRUE]}, [field5 |-> {"value1_OF_MODEL"}],
                          "value1_OF_MODEL"
                        >>
                    ], [
                      indexedArg28 \in
                        {[field6 |->
                            [field7 |-> [field8 |-> FALSE],
                              field9 |-> "value2_OF_MODEL"],
                          field10 |->
                            [ indexedArg29 \in {2} |-> "value2_OF_MODEL" ]]} |->
                        <<
                          {[field3 |-> FALSE]}, [field5 |-> {"value2_OF_MODEL"}],
                          "value2_OF_MODEL"
                        >>
                    ], [
                      indexedArg30 \in
                        {[field6 |->
                            [field7 |-> [field8 |-> TRUE],
                              field9 |-> "value3_OF_MODEL"],
                          field10 |->
                            [ indexedArg31 \in {3} |-> "value3_OF_MODEL" ]]} |->
                        <<
                          {[field3 |-> TRUE]}, [field5 |-> {"value3_OF_MODEL"}],
                          "value3_OF_MODEL"
                        >>
                    ]
                  >>[
                    1
                  ] EXCEPT
                    ![IF FALSE
                    THEN [field6 |->
                        [field7 |-> [field8 |-> FALSE],
                          field9 |-> "default_OF_MODEL"],
                      field10 |->
                        [ terminalArg19 \in { 1, 2, 3 } |-> "default_OF_MODEL" ]]
                    ELSE [field6 |->
                        [field7 |-> [field8 |-> FALSE],
                          field9 |-> "default_OF_MODEL"],
                      field10 |->
                        [ terminalArg20 \in { 1, 2, 3 } |-> "default_OF_MODEL" ]]] =
                      CASE FALSE
                          -> <<
                            { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                                { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                          >>
                        [] FALSE
                          -> <<
                            { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                                { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                          >>
                        [] OTHER
                          -> <<
                            { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                                { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                          >>
                ] EXCEPT
                  ![[
                    terminalArg21 \in { 1, 2, 3 } |->
                      [field6 |->
                          [field7 |-> [field8 |-> FALSE],
                            field9 |-> "default_OF_MODEL"],
                        field10 |->
                          [
                            terminalArg22 \in { 1, 2, 3 } |->
                              "default_OF_MODEL"
                          ]]
                  ][
                    1
                  ]] =
                    <<
                      <<
                        { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                            { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                      >>
                    >>[
                      1
                    ]
              ] EXCEPT
                ![[field6 |->
                    [field7 |-> [field8 |-> FALSE],
                      field9 |-> "default_OF_MODEL"],
                  field10 |->
                    [ terminalArg23 \in { 1, 2, 3 } |-> "default_OF_MODEL" ]]] =
                  <<
                    <<
                      {[field3 |-> TRUE]}, [field5 |-> {"value1_OF_MODEL"}], "value1_OF_MODEL"
                    >>, <<
                      {[field3 |-> FALSE]}, [field5 |-> {"value2_OF_MODEL"}], "value2_OF_MODEL"
                    >>
                  >>[
                    1
                  ]
            ] EXCEPT
              ![[
                terminalArg24 \in { "value1_OF_MODEL", "value2_OF_MODEL" } |->
                  [field6 |->
                      [field7 |-> [field8 |-> FALSE],
                        field9 |-> "default_OF_MODEL"],
                    field10 |->
                      [ terminalArg25 \in { 1, 2, 3 } |-> "default_OF_MODEL" ]]
              ][
                "default_OF_MODEL"
              ]] =
                CASE FALSE
                    -> <<
                      { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                          { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                    >>
                  [] FALSE
                    -> <<
                      { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                          { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                    >>
                  [] FALSE
                    -> <<
                      { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                          { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                    >>
                  [] FALSE
                    -> <<
                      { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                          { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                    >>
                  [] OTHER
                    -> <<
                      { [field3 |-> TRUE], [field3 |-> FALSE] }, [field5 |->
                          { "value1_OF_MODEL", "value2_OF_MODEL" }], "default_OF_MODEL"
                    >>
          ][
            (Append(<<
              [field6 |->
                  [field7 |-> [field8 |-> TRUE], field9 |-> "value1_OF_MODEL"],
                field10 |-> [ indexedArg32 \in {1} |-> "value1_OF_MODEL" ]], [field6 |->
                  [field7 |-> [field8 |-> FALSE], field9 |-> "value2_OF_MODEL"],
                field10 |-> [ indexedArg33 \in {2} |-> "value2_OF_MODEL" ]], [field6 |->
                  [field7 |-> [field8 |-> TRUE], field9 |-> "value3_OF_MODEL"],
                field10 |-> [ indexedArg34 \in {3} |-> "value3_OF_MODEL" ]]
            >>, [field6 |->
                [field7 |-> [field8 |-> FALSE], field9 |-> "default_OF_MODEL"],
              field10 |->
                [ terminalArg35 \in { 1, 2, 3 } |-> "default_OF_MODEL" ]]))[
              (CHOOSE bound36 \in { 1, 2, 3 }: FALSE)
            ]
          ]
          ELSE (CASE FALSE -> <<>>
            [] CHOOSE bound37 \in { TRUE, FALSE }: bound37
              -> <<
                <<
                  {[field3 |-> TRUE]}, [field5 |-> {"value1_OF_MODEL"}], "value1_OF_MODEL"
                >>, <<
                  {[field3 |-> FALSE]}, [field5 |-> {"value2_OF_MODEL"}], "value2_OF_MODEL"
                >>
              >>)[
            <<1>>[1]
          ])[
            1
          ]
        ]
      IN
      [field0 |-> <<<<FALSE, FALSE, "", 1>>>>, field1 |-> FALSE])}
    /\ var1 = ""
    /\ var2
      \in { [field2 |->
            <<
              [ indexedArg38 \in {"value1_OF_MODEL"} |-> "1" ], "value1_OF_MODEL"
            >>],
        [field2 |->
            <<
              [ indexedArg39 \in {"value2_OF_MODEL"} |-> "2" ], "value2_OF_MODEL"
            >>],
        [field2 |->
            <<
              [ indexedArg40 \in {"value3_OF_MODEL"} |-> "3" ], "value3_OF_MODEL"
            >>] }
    /\ step = 0

(*
  @type: (() => Bool);
*)
Next ==
  ((step < 5/\ var1' = ""/\ UNCHANGED (<<var0, var2>>)/\ step' = step + 1))
    \/ UNCHANGED (<<var0, var1, var2, step>>)

(*
  @type: (() => Bool);
*)
Inv == <<>>[step]

(*
  @type: (() => Bool);
*)
Fairness == TRUE

(*
  @type: (() => Bool);
*)
Spec == Init /\ []([Next]_(<<var0, var1, var2, step>>)) /\ Fairness

(*
  @type: (() => Bool);
*)
Prop == TRUE

(*
  @type: (() => Bool);
*)
Liveness == Fairness => Prop

================================================================================
