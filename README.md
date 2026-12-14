# Calculator

A Python command-line calculator that parses, validates and evaluates mathematical expressions.

## Features

- Integer input and fractional results
- Custom operators and precedence
- Three types of minus: binary, unary and sign
- Nested parentheses
- Spaces and tabs
- Custom exception handling

## Operators

| Operator      | Description                  | Precedence |
|:--------------|:-----------------------------| :---: |
| `+`, `-`      | Addition, subtraction        | 1 |
| `*`, `/`      | Multiplication, division     | 2 |
| `-`           | Unary minus                  | 2.5 |
| `^`           | Power                        | 3 |
| `%`           | Modulo                       | 4 |
| `$`, `&`, `@` | Maximum, minimum, average    | 5 |
| `~`, `!` ,`#` | Negation, factorial, hashtag | 6 |
| `-`           | Sign minus                   | 7 |

Operators with equal precedence are evaluated from left to right.

## Usage

Requires Python 3.14.

```bash
python calculator_main.py
```

Example:

```text
Enter Expression: 2+5*3
17.0
```

## Tests

The project includes 135 pytest tests covering simple expressions, complex expressions, invalid input, new hashtag operator and edge cases.

```bash
pip install pytest
python -m pytest -v
```

## Test Results

```text
collected 135 items                                                                                                                                                                

tests/test_complex.py::test_complex_expressions[2 + --(3+4) * 2^2 - 6/3-28] PASSED                                                                                           [  0%]
tests/test_complex.py::test_complex_expressions[((2+3)*4) - (6/2) + 5^2-42] PASSED                                                                                           [  1%]
tests/test_complex.py::test_complex_expressions[10 + 2*(3+4) - (8%3)^2-20] PASSED                                                                                            [  2%]
tests/test_complex.py::test_complex_expressions[2 + (-2)^2 * (3+1) + 0-18] PASSED                                                                                            [  2%]
tests/test_complex.py::test_complex_expressions[(3! + 2^3) * (7%4 + 2)-70] PASSED                                                                                            [  3%]
tests/test_complex.py::test_complex_expressions[(8/4 + 3!) * (2^3 - 5)-24] PASSED                                                                                            [  4%]
tests/test_complex.py::test_complex_expressions[((7$3) + (4&2)) * (6@2)-36] PASSED                                                                                           [  5%]
tests/test_complex.py::test_complex_expressions[(5! / 10) + (2^3 * 4)-44] PASSED                                                                                             [  5%]
tests/test_complex.py::test_complex_expressions[((2+3)^2 - 4!) * (8/2)-4] PASSED                                                                                             [  6%]
tests/test_complex.py::test_complex_expressions[(~-3! + 2^2) * (7 - 4)-30] PASSED                                                                                            [  7%]
tests/test_complex.py::test_complex_expressions[(2^3^2 + 4!) / (5 + 6)-8] PASSED                                                                                             [  8%]
tests/test_complex.py::test_complex_expressions[(2*-3 + 4!) * (8%3 + 1)-54] PASSED                                                                                           [  8%]
tests/test_complex.py::test_complex_expressions[(7$3 + 4&2) * (8@4 + 1)-63] PASSED                                                                                           [  9%]
tests/test_complex.py::test_complex_expressions[((3+2)! / 10) - (2^3-1)-5] PASSED                                                                                            [ 10%]
tests/test_complex.py::test_complex_expressions[(-2^2 + 3!) * (5 + 2^2)-18] PASSED                                                                                           [ 11%]
tests/test_complex.py::test_complex_expressions[(2--3 + 4!) / (3 + 2^2)-4.142857142857143] PASSED                                                                            [ 11%]
tests/test_complex.py::test_complex_expressions[((8%3)^2 + 3!) * (4-2)-20] PASSED                                                                                            [ 12%]
tests/test_complex.py::test_complex_expressions[(2^(-3) + 7/8) * (3!+2)-8] PASSED                                                                                            [ 13%]
tests/test_complex.py::test_complex_expressions[((2@4) + (3$5)) * (9&4)-32] PASSED                                                                                           [ 14%]
tests/test_complex.py::test_complex_expressions[(2*-(3+4) + 5!) / (2+3)-21.2] PASSED                                                                                         [ 14%]
tests/test_edge_cases.py::test_valid_edge_cases[2^3^2-64] PASSED                                                                                                             [ 15%]
tests/test_edge_cases.py::test_valid_edge_cases[8/4*2-4] PASSED                                                                                                              [ 16%]
tests/test_edge_cases.py::test_valid_edge_cases[10-3+2-9] PASSED                                                                                                             [ 17%]
tests/test_edge_cases.py::test_valid_edge_cases[8@4@2-4] PASSED                                                                                                              [ 17%]
tests/test_edge_cases.py::test_valid_edge_cases[-2^2--4] PASSED                                                                                                              [ 18%]
tests/test_edge_cases.py::test_valid_edge_cases[--2^2-4] PASSED                                                                                                              [ 19%]
tests/test_edge_cases.py::test_valid_edge_cases[---2^2--4] PASSED                                                                                                            [ 20%]
tests/test_edge_cases.py::test_valid_edge_cases[-3!--6] PASSED                                                                                                               [ 20%]
tests/test_edge_cases.py::test_valid_edge_cases[--3!-6] PASSED                                                                                                               [ 21%]
tests/test_edge_cases.py::test_valid_edge_cases[2--3-5] PASSED                                                                                                               [ 22%]
tests/test_edge_cases.py::test_valid_edge_cases[2---3--1] PASSED                                                                                                             [ 22%]
tests/test_edge_cases.py::test_valid_edge_cases[2----3-5] PASSED                                                                                                             [ 23%]
tests/test_edge_cases.py::test_valid_edge_cases[2^-3-0.125] PASSED                                                                                                           [ 24%]
tests/test_edge_cases.py::test_valid_edge_cases[2*-3--6] PASSED                                                                                                              [ 25%]
tests/test_edge_cases.py::test_valid_edge_cases[2*-(3+4)--14] PASSED                                                                                                         [ 25%]
tests/test_edge_cases.py::test_valid_edge_cases[2--(3+4)-9] PASSED                                                                                                           [ 26%]
tests/test_edge_cases.py::test_valid_edge_cases[~-3-3] PASSED                                                                                                                [ 27%]
tests/test_edge_cases.py::test_valid_edge_cases[~--3--3] PASSED                                                                                                              [ 28%]
tests/test_edge_cases.py::test_valid_edge_cases[~-3!-6] PASSED                                                                                                               [ 28%]
tests/test_edge_cases.py::test_valid_edge_cases[3+~-3-6] PASSED                                                                                                              [ 29%]
tests/test_edge_cases.py::test_valid_edge_cases[0!-1] PASSED                                                                                                                 [ 30%]
tests/test_edge_cases.py::test_valid_edge_cases[1!-1] PASSED                                                                                                                 [ 31%]
tests/test_edge_cases.py::test_valid_edge_cases[3!!-720] PASSED                                                                                                              [ 31%]
tests/test_edge_cases.py::test_valid_edge_cases[(6/2)!-6] PASSED                                                                                                             [ 32%]
tests/test_edge_cases.py::test_valid_edge_cases[((((2))))-2] PASSED                                                                                                          [ 33%]
tests/test_edge_cases.py::test_valid_edge_cases[-(-2^2)-4] PASSED                                                                                                            [ 34%]
tests/test_edge_cases.py::test_valid_edge_cases[2*(-3)^2-18] PASSED                                                                                                          [ 34%]
tests/test_edge_cases.py::test_valid_edge_cases[-(2+3)^2--25] PASSED                                                                                                         [ 35%]
tests/test_edge_cases.py::test_valid_edge_cases[ 2 + 3 -5] PASSED                                                                                                            [ 36%]
tests/test_edge_cases.py::test_valid_edge_cases[\t2+\t3-5] PASSED                                                                                                            [ 37%]
tests/test_edge_cases.py::test_valid_edge_cases[0+0-0] PASSED                                                                                                                [ 37%]
tests/test_edge_cases.py::test_valid_edge_cases[0*5-0] PASSED                                                                                                                [ 38%]
tests/test_edge_cases.py::test_valid_edge_cases[0/5-0] PASSED                                                                                                                [ 39%]
tests/test_edge_cases.py::test_valid_edge_cases[5^0-1] PASSED                                                                                                                [ 40%]
tests/test_edge_cases.py::test_invalid_edge_cases[-] PASSED                                                                                                                  [ 40%]
tests/test_edge_cases.py::test_invalid_edge_cases[--] PASSED                                                                                                                 [ 41%]
tests/test_edge_cases.py::test_invalid_edge_cases[2-] PASSED                                                                                                                 [ 42%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+-] PASSED                                                                                                                [ 42%]
tests/test_edge_cases.py::test_invalid_edge_cases[2*-] PASSED                                                                                                                [ 43%]
tests/test_edge_cases.py::test_invalid_edge_cases[+2] PASSED                                                                                                                 [ 44%]
tests/test_edge_cases.py::test_invalid_edge_cases[2++2] PASSED                                                                                                               [ 45%]
tests/test_edge_cases.py::test_invalid_edge_cases[2-+2] PASSED                                                                                                               [ 45%]
tests/test_edge_cases.py::test_invalid_edge_cases[-~3] PASSED                                                                                                                [ 46%]
tests/test_edge_cases.py::test_invalid_edge_cases[--~--3] PASSED                                                                                                             [ 47%]
tests/test_edge_cases.py::test_invalid_edge_cases[~~3] PASSED                                                                                                                [ 48%]
tests/test_edge_cases.py::test_invalid_edge_cases[~-~3] PASSED                                                                                                               [ 48%]
tests/test_edge_cases.py::test_invalid_edge_cases[3~] PASSED                                                                                                                 [ 49%]
tests/test_edge_cases.py::test_invalid_edge_cases[3~2] PASSED                                                                                                                [ 50%]
tests/test_edge_cases.py::test_invalid_edge_cases[~] PASSED                                                                                                                  [ 51%]
tests/test_edge_cases.py::test_invalid_edge_cases[2--~3] PASSED                                                                                                              [ 51%]
tests/test_edge_cases.py::test_invalid_edge_cases[!3] PASSED                                                                                                                 [ 52%]
tests/test_edge_cases.py::test_invalid_edge_cases[2--3!] PASSED                                                                                                              [ 53%]
tests/test_edge_cases.py::test_invalid_edge_cases[~--3!] PASSED                                                                                                              [ 54%]
tests/test_edge_cases.py::test_invalid_edge_cases[(-3)!] PASSED                                                                                                              [ 54%]
tests/test_edge_cases.py::test_invalid_edge_cases[(5/2)!] PASSED                                                                                                             [ 55%]
tests/test_edge_cases.py::test_invalid_edge_cases[3!2] PASSED                                                                                                                [ 56%]
tests/test_edge_cases.py::test_invalid_edge_cases[()] PASSED                                                                                                                 [ 57%]
tests/test_edge_cases.py::test_invalid_edge_cases[(2] PASSED                                                                                                                 [ 57%]
tests/test_edge_cases.py::test_invalid_edge_cases[2)] PASSED                                                                                                                 [ 58%]
tests/test_edge_cases.py::test_invalid_edge_cases[((2)] PASSED                                                                                                               [ 59%]
tests/test_edge_cases.py::test_invalid_edge_cases[2(3)] PASSED                                                                                                               [ 60%]
tests/test_edge_cases.py::test_invalid_edge_cases[(2)3] PASSED                                                                                                               [ 60%]
tests/test_edge_cases.py::test_invalid_edge_cases[(2)(3)] PASSED                                                                                                             [ 61%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+(3+)4] PASSED                                                                                                            [ 62%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+(3-)4] PASSED                                                                                                            [ 62%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+[3]] PASSED                                                                                                              [ 63%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+{3}] PASSED                                                                                                              [ 64%]
tests/test_edge_cases.py::test_invalid_edge_cases[2/0] PASSED                                                                                                                [ 65%]
tests/test_edge_cases.py::test_invalid_edge_cases[2%0] PASSED                                                                                                                [ 65%]
tests/test_edge_cases.py::test_invalid_edge_cases[0^-1] PASSED                                                                                                               [ 66%]
tests/test_edge_cases.py::test_invalid_edge_cases[(-2)^(1/2)] PASSED                                                                                                         [ 67%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+abc] PASSED                                                                                                              [ 68%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+?] PASSED                                                                                                                [ 68%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+\xb2] PASSED                                                                                                             [ 69%]
tests/test_edge_cases.py::test_invalid_edge_cases[2+\u2460] PASSED                                                                                                           [ 70%]
tests/test_invalid.py::test_invalid_expressions[2*^3] PASSED                                                                                                                 [ 71%]
tests/test_invalid.py::test_invalid_expressions[abcdef] PASSED                                                                                                               [ 71%]
tests/test_invalid.py::test_invalid_expressions[] PASSED                                                                                                                     [ 72%]
tests/test_invalid.py::test_invalid_expressions[ \t \t ] PASSED                                                                                                              [ 73%]
tests/test_invalid.py::test_invalid_expressions[2-+3] PASSED                                                                                                                 [ 74%]
tests/test_new_operator.py::test_valid_digit_sum[(12345# + 9876#) * (456# - 111#)-540] PASSED                                                                                [ 74%]
tests/test_new_operator.py::test_valid_digit_sum[(999## + 888##) * (123# + 400#)-150] PASSED                                                                                 [ 75%]
tests/test_new_operator.py::test_valid_digit_sum[(2^12# + 3^21#) * (1001# + 999#)-1015] PASSED                                                                               [ 76%]
tests/test_new_operator.py::test_valid_digit_sum[((345+678)# + (1234*2)#) * (9999## + 101#)-286] PASSED                                                                      [ 77%]
tests/test_new_operator.py::test_valid_digit_sum[(123# * 456# + 789#)# + (9009# * 101#)#-15] PASSED                                                                          [ 77%]
tests/test_new_operator.py::test_valid_digit_sum[(98765# - 12345#) * (10000# + (999-111)#)-500] PASSED                                                                       [ 78%]
tests/test_new_operator.py::test_valid_digit_sum[(((123#)!)# + (5!)#) * (999# - 111#)-288] PASSED                                                                            [ 79%]
tests/test_new_operator.py::test_invalid_digit_sum[(123# + 456#) * (-789)#] PASSED                                                                                           [ 80%]
tests/test_new_operator.py::test_invalid_digit_sum[((123# - 456#) * 2)# + 999##] PASSED                                                                                      [ 80%]
tests/test_new_operator.py::test_invalid_digit_sum[(100# + 200# - 999##)# * (456# + 789#)] PASSED                                                                            [ 81%]
tests/test_simple.py::test_simple_expressions[5+3-8] PASSED                                                                                                                  [ 82%]
tests/test_simple.py::test_simple_expressions[5-3-2] PASSED                                                                                                                  [ 82%]
tests/test_simple.py::test_simple_expressions[5*3-15] PASSED                                                                                                                 [ 83%]
tests/test_simple.py::test_simple_expressions[5/2-2.5] PASSED                                                                                                                [ 84%]
tests/test_simple.py::test_simple_expressions[2^3-8] PASSED                                                                                                                  [ 85%]
tests/test_simple.py::test_simple_expressions[7%3-1] PASSED                                                                                                                  [ 85%]
tests/test_simple.py::test_simple_expressions[7$3-7] PASSED                                                                                                                  [ 86%]
tests/test_simple.py::test_simple_expressions[7&3-3] PASSED                                                                                                                  [ 87%]
tests/test_simple.py::test_simple_expressions[5@2-3.5] PASSED                                                                                                                [ 88%]
tests/test_simple.py::test_simple_expressions[~3--3] PASSED                                                                                                                  [ 88%]
tests/test_simple.py::test_simple_expressions[5!-120] PASSED                                                                                                                 [ 89%]
tests/test_simple.py::test_simple_expressions[-2^2--4] PASSED                                                                                                                [ 90%]
tests/test_simple.py::test_simple_expressions[2+-2^2-6] PASSED                                                                                                               [ 91%]
tests/test_simple.py::test_simple_expressions[2--3-5] PASSED                                                                                                                 [ 91%]
tests/test_simple.py::test_simple_expressions[2+5*3-17] PASSED                                                                                                               [ 92%]
tests/test_simple.py::test_simple_expressions[2.5+3.7-6.2] PASSED                                                                                                            [ 93%]
tests/test_simple.py::test_simple_expressions[0.1+0.2-0.3] PASSED                                                                                                            [ 94%]
tests/test_simple.py::test_simple_expressions[-2.5^2--6.25] PASSED                                                                                                           [ 94%]
tests/test_simple.py::test_simple_expressions[2*-3.5--7] PASSED                                                                                                              [ 95%]
tests/test_simple.py::test_simple_expressions[2.5^2-6.25] PASSED                                                                                                             [ 96%]
tests/test_simple.py::test_simple_expressions[5.5%2-1.5] PASSED                                                                                                              [ 97%]
tests/test_simple.py::test_simple_expressions[~2.5--2.5] PASSED                                                                                                              [ 97%]
tests/test_simple.py::test_simple_expressions[.5+1.5-2] PASSED                                                                                                               [ 98%]
tests/test_simple.py::test_simple_expressions[5.+2.5-7.5] PASSED                                                                                                             [ 99%]
tests/test_simple.py::test_simple_expressions[5.0!-120] PASSED                                                                                                               [100%]

=============================================================================== 135 passed in 0.21s ===============================================================================
```