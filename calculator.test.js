const test = require('node:test');
const assert = require('node:assert/strict');
const {
  createInitialState,
  inputDigit,
  inputDecimal,
  toggleSign,
  chooseOperator,
  compute,
  equals,
  clear,
  formatDisplay,
} = require('./calculator.js');

function typeDigits(state, digits) {
  return digits.split('').reduce((s, d) => inputDigit(s, d), state);
}

// FR-1: Basic Arithmetic Operations

test('AC-1.1: addition returns sum', () => {
  assert.equal(compute(4, 'ADD', 3), 7);
});

test('AC-1.2: subtraction returns difference', () => {
  assert.equal(compute(10, 'SUBTRACT', 4), 6);
});

test('AC-1.3: multiplication returns product', () => {
  assert.equal(compute(3, 'MULTIPLY', 5), 15);
});

test('AC-1.4: division returns quotient', () => {
  assert.equal(compute(20, 'DIVIDE', 4), 5);
});

test('AC-1.5: division supports decimal results', () => {
  assert.equal(compute(7, 'DIVIDE', 2), 3.5);
});

test('AC-1.6: division by zero returns an error without throwing', () => {
  const result = compute(5, 'DIVIDE', 0);
  assert.equal(result.error, 'Cannot divide by zero');

  let state = createInitialState();
  state = typeDigits(state, '5');
  state = chooseOperator(state, 'DIVIDE');
  state = typeDigits(state, '0');
  assert.doesNotThrow(() => {
    state = equals(state);
  });
  assert.equal(state.errorState, true);
  assert.equal(state.displayValue, 'Cannot divide by zero');
});

// FR-2: Numeric Input Entry

test('AC-2.1: digit presses append to the display', () => {
  let state = createInitialState();
  state = typeDigits(state, '123');
  assert.equal(state.displayValue, '123');
});

test('AC-2.2: a second decimal point press is ignored', () => {
  let state = createInitialState();
  state = typeDigits(state, '1');
  state = inputDecimal(state);
  state = typeDigits(state, '5');
  state = inputDecimal(state);
  assert.equal(state.displayValue, '1.5');
});

test('AC-2.3: input is capped at 15 significant digits', () => {
  let state = createInitialState();
  state = typeDigits(state, '1234567890123456');
  assert.equal(state.displayValue, '123456789012345');
});

test('AC-2.4: leading zeros are not permitted except for "0."', () => {
  let state = createInitialState();
  state = inputDigit(state, '0');
  state = inputDigit(state, '5');
  assert.equal(state.displayValue, '5');

  let state2 = createInitialState();
  state2 = inputDigit(state2, '0');
  state2 = inputDecimal(state2);
  assert.equal(state2.displayValue, '0.');
});

// FR-3: Operator Selection

test('AC-3.1: selecting an operator retains the first operand', () => {
  let state = createInitialState();
  state = typeDigits(state, '4');
  state = chooseOperator(state, 'ADD');
  assert.equal(state.firstOperand, 4);
  assert.equal(state.operator, 'ADD');
});

test('AC-3.2: choosing a new operator before the second operand replaces it', () => {
  let state = createInitialState();
  state = typeDigits(state, '4');
  state = chooseOperator(state, 'ADD');
  state = chooseOperator(state, 'MULTIPLY');
  assert.equal(state.operator, 'MULTIPLY');
  assert.equal(state.firstOperand, 4);
});

// FR-4: Result Computation (Equals)

test('AC-4.1: equals computes and displays the correct result', () => {
  let state = createInitialState();
  state = typeDigits(state, '4');
  state = chooseOperator(state, 'ADD');
  state = typeDigits(state, '3');
  state = equals(state);
  assert.equal(state.displayValue, '7');
});

test('AC-4.2: equals with no operator selected does not alter the display', () => {
  let state = createInitialState();
  state = typeDigits(state, '9');
  const before = state.displayValue;
  state = equals(state);
  assert.equal(state.displayValue, before);
});

test('AC-4.3: repeated equals repeats the last operation', () => {
  let state = createInitialState();
  state = typeDigits(state, '5');
  state = chooseOperator(state, 'ADD');
  state = typeDigits(state, '3');
  state = equals(state);
  assert.equal(state.displayValue, '8');
  state = equals(state);
  assert.equal(state.displayValue, '11');
});

// FR-5: Clear and Reset

test('AC-5.1: clear resets operands, operator, and display', () => {
  let state = createInitialState();
  state = typeDigits(state, '4');
  state = chooseOperator(state, 'ADD');
  state = typeDigits(state, '3');
  state = clear(state);
  assert.equal(state.displayValue, '0');
  assert.equal(state.firstOperand, null);
  assert.equal(state.secondOperand, null);
  assert.equal(state.operator, null);
});

test('AC-5.2: after clear, the next digit press starts a fresh input', () => {
  let state = createInitialState();
  state = typeDigits(state, '4');
  state = chooseOperator(state, 'ADD');
  state = typeDigits(state, '3');
  state = clear(state);
  state = inputDigit(state, '7');
  assert.equal(state.displayValue, '7');
});

// FR-6: Display

test('AC-6.1: display shows "0" on initial load and after clear', () => {
  const initial = createInitialState();
  assert.equal(initial.displayValue, '0');
  const cleared = clear(initial);
  assert.equal(cleared.displayValue, '0');
});

test('AC-6.2: display updates immediately as digits are entered', () => {
  let state = createInitialState();
  state = inputDigit(state, '1');
  assert.equal(state.displayValue, '1');
  state = inputDigit(state, '2');
  assert.equal(state.displayValue, '12');
});

test('AC-6.3: results exceeding 15 significant digits render in scientific notation', () => {
  const formatted = formatDisplay(12345678901234567);
  assert.equal(formatted, '1.23456789012346e+16');
});

test('AC-6.4: error messages replace the numeric display', () => {
  let state = createInitialState();
  state = typeDigits(state, '5');
  state = chooseOperator(state, 'DIVIDE');
  state = typeDigits(state, '0');
  state = equals(state);
  assert.equal(state.errorState, true);
  assert.equal(state.displayValue, 'Cannot divide by zero');
});

// Extra: sign toggle and operand chaining behavior described in the plan

test('toggleSign flips the sign of the current display value', () => {
  let state = createInitialState();
  state = typeDigits(state, '5');
  state = toggleSign(state);
  assert.equal(state.displayValue, '-5');
  state = toggleSign(state);
  assert.equal(state.displayValue, '5');
});
