// ============================================================
// Exercício 01 — Calculadora
// ============================================================

function calcular(a, b, operacao) {
  switch (operacao) {
    case "+": return a + b;
    case "-": return a - b;
    case "*": return a * b;
    case "/":
      if (b === 0) throw new Error("Divisão por zero não é permitida");
      return a / b;
    case "%": return a % b;
    default:
      throw new Error(`Operação "${operacao}" não reconhecida`);
  }
}

// Testes
console.log("10 + 5 =", calcular(10, 5, "+"));  // 15
console.log("10 - 3 =", calcular(10, 3, "-"));  // 7
console.log("4  * 6 =", calcular(4, 6, "*"));   // 24
console.log("15 / 3 =", calcular(15, 3, "/"));  // 5
console.log("10 % 3 =", calcular(10, 3, "%"));  // 1

try {
  calcular(5, 0, "/");
} catch (e) {
  console.error("Erro esperado:", e.message);
}

try {
  calcular(5, 3, "^");
} catch (e) {
  console.error("Erro esperado:", e.message);
}