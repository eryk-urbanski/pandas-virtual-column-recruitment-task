# Step 1
#   validate column names (^[A-Za-z_]+$ regex for each column, old and potential new)
#   ? also check if no overwrite? (new column same name as old)
#   return empty df if no matjch
# Step 2
#   approach 1:
#       parse role 
#           tokenize by spaces (but this will break on col1*col2 + col3)
#           if some name -> check if column exists
#           if operator -> chekc if in +,-,*
#           if number -> ok?
#   approach 2:
#       tests seem to have only expressions with one operator and two operands -> i could use a simple regex in this case, but if i assume i want to support formulas with more than one oeprator, which I do, then regex tokenization is better
#       after regex tokenization, check if tokens match structure: operand then operator then operand...
#       order of operations might be harder to implement -> let's compute left-to-right and not support operator precedence for now
# Step 3
#   apply computations on df columns (left to right)
# Step 4
#   copy original df
#   add newly computed column

import pandas as pd
import re

OPERATORS = {"+", "-", "*"}

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    name_pattern = re.compile(r"^[A-Za-z_]+$")

    if (
        not name_pattern.fullmatch(new_column)
        or new_column in df.columns
        or not all(name_pattern.fullmatch(c) for c in df.columns)
    ):
        return pd.DataFrame([])
    
    token_pattern = re.compile(r"[A-Za-z_]+|\d+|[\+\-\*]")
    tokens = token_pattern.findall(role)
    if not tokens:
        return pd.DataFrame([])
    if len(tokens) % 2 == 0:
        return pd.DataFrame([])
    for i, token in enumerate(tokens):
        if i % 2 == 0:  # operand position
            if not (name_pattern.match(token) or token.isdigit()):
                return pd.DataFrame([])
        else:  # operator position
            if token not in OPERATORS:
                return pd.DataFrame([])
    
    operators = tokens[1::2]
    operands = []
    for i in range(0, len(tokens), 2):
        token = tokens[i]
        if token.isdigit():
            operands.append(int(token))
        elif token in df.columns:
            operands.append(df[token])
        else:
            return pd.DataFrame([])
    
    result = operands[0]
    for op, value in zip(operators, operands[1:]):
        if op == "+":
            result = result + value
        elif op == "-":
            result = result - value
        elif op == "*":
            result = result * value

    result_df = df.copy()
    result_df[new_column] = result
    return result_df