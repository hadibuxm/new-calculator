// Calculator state machine and arithmetic logic (FRD: Simple Calculator)

function createInitialState() {
  return {
    firstOperand: null,
    secondOperand: null,
    operator: null,
    displayValue: '0',
    waitingForSecondOperand: false,
    errorState: false,
    lastOperator: null,
    lastSecondOperand: null,
  };
}

function countSignificantDigits(str) {
  const cleaned = str.replace('-', '').replace('.', '').replace(/^0+/, '');
  return cleaned.length === 0 ? 1 : cleaned.length;
}

function compute(firstOperand, operator, secondOperand) {
  switch (operator) {
    case 'ADD':
      return firstOperand + secondOperand;
    case 'SUBTRACT':
      return firstOperand - secondOperand;
    case 'MULTIPLY':
      return firstOperand * secondOperand;
    case 'DIVIDE':
      if (secondOperand === 0) {
        return { error: 'Cannot divide by zero' };
      }
      return firstOperand / secondOperand;
    default:
      return secondOperand;
  }
}

function formatDisplay(value) {
  if (typeof value === 'string') return value;
  if (!Number.isFinite(value)) return 'Error';
  if (value === 0) return '0';
  const precise = value.toPrecision(15);
  if (precise.includes('e')) return precise;
  return Number(precise).toString();
}

function inputDigit(state, digit) {
  if (state.errorState) {
    state = createInitialState();
  }
  if (state.waitingForSecondOperand) {
    return {
      ...state,
      displayValue: digit,
      waitingForSecondOperand: false,
    };
  }
  const current = state.displayValue;
  if (current === '0' || current === '-0') {
    if (digit === '0') return { ...state };
    const sign = current.startsWith('-') ? '-' : '';
    return { ...state, displayValue: sign + digit };
  }
  if (countSignificantDigits(current) >= 15) {
    return { ...state };
  }
  return { ...state, displayValue: current + digit };
}

function inputDecimal(state) {
  if (state.errorState) {
    state = createInitialState();
  }
  if (state.waitingForSecondOperand) {
    return { ...state, displayValue: '0.', waitingForSecondOperand: false };
  }
  if (state.displayValue.includes('.')) return { ...state };
  return { ...state, displayValue: state.displayValue + '.' };
}

function toggleSign(state) {
  if (state.errorState) return createInitialState();
  if (state.displayValue === '0') return { ...state };
  if (state.displayValue.startsWith('-')) {
    return { ...state, displayValue: state.displayValue.slice(1) };
  }
  return { ...state, displayValue: '-' + state.displayValue };
}

function chooseOperator(state, operator) {
  if (state.errorState) return state;
  if (state.firstOperand === null) {
    return {
      ...state,
      firstOperand: parseFloat(state.displayValue),
      operator,
      waitingForSecondOperand: true,
    };
  }
  if (state.waitingForSecondOperand) {
    return { ...state, operator };
  }
  const secondOperand = parseFloat(state.displayValue);
  const result = compute(state.firstOperand, state.operator, secondOperand);
  if (result && result.error) {
    return { ...state, errorState: true, displayValue: result.error };
  }
  return {
    ...state,
    firstOperand: result,
    displayValue: formatDisplay(result),
    operator,
    waitingForSecondOperand: true,
  };
}

function equals(state) {
  if (state.errorState) return state;
  if (state.operator !== null) {
    const secondOperand = parseFloat(state.displayValue);
    const result = compute(state.firstOperand, state.operator, secondOperand);
    if (result && result.error) {
      return { ...state, errorState: true, displayValue: result.error };
    }
    return {
      ...state,
      firstOperand: result,
      secondOperand,
      operator: null,
      displayValue: formatDisplay(result),
      waitingForSecondOperand: true,
      lastOperator: state.operator,
      lastSecondOperand: secondOperand,
    };
  }
  if (state.lastOperator !== null && state.lastSecondOperand !== null) {
    const firstOperand = parseFloat(state.displayValue);
    const result = compute(firstOperand, state.lastOperator, state.lastSecondOperand);
    if (result && result.error) {
      return { ...state, errorState: true, displayValue: result.error };
    }
    return {
      ...state,
      firstOperand: result,
      displayValue: formatDisplay(result),
      waitingForSecondOperand: true,
    };
  }
  return state;
}

function clear() {
  return createInitialState();
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    createInitialState,
    inputDigit,
    inputDecimal,
    toggleSign,
    chooseOperator,
    compute,
    equals,
    clear,
    formatDisplay,
  };
}

if (typeof document !== 'undefined') {
  document.addEventListener('DOMContentLoaded', () => {
    let state = createInitialState();
    const displayEl = document.getElementById('display');
    const buttons = document.querySelectorAll('[data-action]');

    function render() {
      displayEl.textContent = state.displayValue;
      displayEl.classList.toggle('error', state.errorState);
      buttons.forEach((btn) => {
        if (btn.dataset.action === 'operator') {
          btn.classList.toggle(
            'active',
            state.operator === btn.dataset.operator && state.waitingForSecondOperand
          );
        }
      });
    }

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const { action, digit, operator } = btn.dataset;
        switch (action) {
          case 'digit':
            state = inputDigit(state, digit);
            break;
          case 'decimal':
            state = inputDecimal(state);
            break;
          case 'sign':
            state = toggleSign(state);
            break;
          case 'operator':
            state = chooseOperator(state, operator);
            break;
          case 'equals':
            state = equals(state);
            break;
          case 'clear':
            state = clear();
            break;
          default:
            break;
        }
        render();
      });
    });

    render();
  });
}
