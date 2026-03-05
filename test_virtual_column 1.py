import pandas as pd
from solution import add_virtual_column


def test_sum_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns = ["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 2]] * 2, columns = ["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one+label_two", "label_three")
    assert df_result.equals(df_expected), f"The function should sum the columns: label_one and label_two.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"


def test_multiplication_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns = ["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 1]] * 2, columns = ["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one * label_two", "label_three")
    assert df_result.equals(df_expected), f"The function should multiply the columns: label_one and label_two.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"


def test_subtraction_of_two_columns():
    df = pd.DataFrame([[1, 1]] * 2, columns = ["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 0]] * 2, columns = ["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one - label_two", "label_three")
    assert df_result.equals(df_expected), f"The function should subtract the columns: label_one and label_two.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"


def test_empty_result_when_invalid_labels():
    df = pd.DataFrame([[1, 2]] * 3, columns = ["label_one", "label_two"])
    df_result = add_virtual_column(df, "label_one + label_two", "label3")
    assert df_result.empty, f"Should return an empty df when the \"new_column\" is invalid.\n\nResult:\n\n{df_result}\n\nExpected:\n\nEmpty df"


def test_empty_result_when_invalid_rules():
    df = pd.DataFrame([[1, 1]] * 2, columns = ["label_one", "label_two"])
    df_result = add_virtual_column(df, "label&one + label_two", "label_three")
    assert df_result.empty, f"Should return an empty df when the role have invalid character: '&'.\n\nResult:\n\n{df_result}\n\nExpected:\n\nEmpty df"
    df_result = add_virtual_column(df, "label_five + label_two", "label_three")
    assert df_result.empty, f"Should return an empty df when the role have a column which isn't in the df: 'label_five'.\n\nResult:\n\n{df_result}\n\nExpected:\n\nEmpty df"


def test_when_extra_spaces_in_rules():
    df = pd.DataFrame([[1, 1]] * 2, columns = ["label_one", "label_two"])
    df_expected = pd.DataFrame([[1, 1, 2]] * 2, columns = ["label_one", "label_two", "label_three"])
    df_result = add_virtual_column(df, "label_one + label_two ", "label_three")
    assert df_result.equals(df_expected), f"Should work when the role have spaces between the operation and the column.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"
    df_result = add_virtual_column(df, "  label_one + label_two ", "label_three")
    assert df_result.equals(df_expected), f"Should work when the role have extra spaces in the start/end.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"


# my tests (used chatgpt for them)

def test_two_operators():
    df = pd.DataFrame([[1, 2, 3], [4, 5, 6]], columns=["a", "b", "c"])
    # Left-to-right evaluation: (a + b) * c
    df_expected = pd.DataFrame([[1, 2, 3, (1 + 2) * 3], [4, 5, 6, (4 + 5) * 6]], 
                               columns=["a", "b", "c", "result"])
    
    df_result = add_virtual_column(df, "a+b*c", "result")
    assert df_result.equals(df_expected), f"Should correctly handle an expression with two operators.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"
    
    # Another variation: a * b + c → left-to-right: (a * b) + c
    df_expected2 = pd.DataFrame([[1, 2, 3, (1 * 2) + 3], [4, 5, 6, (4 * 5) + 6]], 
                                columns=["a", "b", "c", "result"])
    
    df_result2 = add_virtual_column(df, "a*b+c", "result")
    assert df_result2.equals(df_expected2), f"Should correctly handle another expression with two operators.\n\nResult:\n\n{df_result2}\n\nExpected:\n\n{df_expected2}"

def test_invalid_operator():
    df = pd.DataFrame([[1, 1]], columns=["a", "b"])
    df_result = add_virtual_column(df, "a/b", "c")  # / is invalid
    assert df_result.empty, f"Should return empty DataFrame for invalid operator.\n\nResult:\n\n{df_result}"

def test_non_existing_column():
    df = pd.DataFrame([[1, 1]], columns=["a", "b"])
    df_result = add_virtual_column(df, "a+z", "c")  # 'z' does not exist
    assert df_result.empty, f"Should return empty DataFrame when the role references a non-existing column.\n\nResult:\n\n{df_result}"

def test_constant_operand():
    df = pd.DataFrame([[1, 2]], columns=["a", "b"])
    df_expected = pd.DataFrame([[1, 2, 6]], columns=["a", "b", "c"])  # (a + b) * 2 = (1 + 2) * 2 = 6
    df_result = add_virtual_column(df, "a+b*2", "c")
    assert df_result.equals(df_expected), f"Should correctly handle numeric constants in the expression.\n\nResult:\n\n{df_result}\n\nExpected:\n\n{df_expected}"