# Calculator Test Cases

I wrote these test cases for a basic calculator that can add, subtract, multiply and divide. I checked normal inputs first and then wrong inputs.

Note: I have assumed the calculator solves the full expression using BODMAS and supports brackets.

Precondition for all test cases: the calculator is open and the screen is clear.

## Valid inputs

### TC01 - Add two numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `25+17` and press `=`
- **Expected result:** 42

### TC02 - Subtract two numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `50-18` and press `=`
- **Expected result:** 32

### TC03 - Multiply two numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `12*8` and press `=`
- **Expected result:** 96

### TC04 - Divide two numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `144/12` and press `=`
- **Expected result:** 12

### TC05 - Add two negative numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `-15+(-10)` and press `=`
- **Expected result:** -25

### TC06 - Subtract a negative number

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `10-(-5)` and press `=`
- **Expected result:** 15

### TC07 - Multiply two negative numbers

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `-6*-7` and press `=`
- **Expected result:** 42

### TC08 - Divide a negative number

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `-48/6` and press `=`
- **Expected result:** -8

### TC09 - Add decimals

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `0.1+0.2` and press `=`
- **Expected result:** 0.3 (not 0.30000000000000004)

### TC10 - Multiply decimals

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `2.5*4.2` and press `=`
- **Expected result:** 10.5

### TC11 - Answer with repeating decimals

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `10/3` and press `=`
- **Expected result:** 3.333333... and it should fit on the screen

### TC12 - Multiply by zero

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `987*0` and press `=`
- **Expected result:** 0

## BODMAS

### TC13 - Multiply before add

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `2+3*4` and press `=`
- **Expected result:** 14, not 20

### TC14 - Divide before subtract

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `20-12/4` and press `=`
- **Expected result:** 17

### TC15 - Brackets first

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `(2+3)*4` and press `=`
- **Expected result:** 20

### TC16 - Divide and multiply from left to right

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `100/5*2` and press `=`
- **Expected result:** 40

### TC17 - Brackets inside brackets

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `((8+2)*(6-3))/5` and press `=`
- **Expected result:** 6

## Invalid inputs

### TC18 - Divide by zero

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `5/0` and press `=`
- **Expected result:** Shows "Cannot divide by zero"

### TC19 - Zero divided by zero

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `0/0` and press `=`
- **Expected result:** Shows an error like "Undefined"

### TC20 - Letters as input

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `abc+5` and press `=`
- **Expected result:** Shows "Invalid input"

### TC21 - Special symbols

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `5$+3` and press `=`
- **Expected result:** Shows "Invalid input"

### TC22 - Two operators together

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `5+*3` and press `=`
- **Expected result:** Shows a syntax error

### TC23 - Operator at the end

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `8+` and press `=`
- **Expected result:** Shows an error for incomplete input

### TC24 - Two decimal points

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `1.2.3+4` and press `=`
- **Expected result:** Shows "Invalid number"

### TC25 - Bracket not closed

- **Precondition:** Calculator is open and cleared
- **Steps:** Type `(2+3` and press `=`
- **Expected result:** Shows a bracket error

### TC26 - Press equals without typing

- **Precondition:** Calculator is open and cleared
- **Steps:** Press `=`
- **Expected result:** Nothing happens or it shows 0. It should not crash.
