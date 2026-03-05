// ============================================================
// 02 — Operadores
// ============================================================

// ── Operadores Aritméticos ───────────────────────────────────

const a = 10;
const b = 3;

console.log(a + b);   // 13 — soma
console.log(a - b);   // 7  — subtração
console.log(a * b);   // 30 — multiplicação
console.log(a / b);   // 3.333... — divisão
console.log(a % b);   // 1  — módulo (resto da divisão)
console.log(a ** b);  // 1000 — exponenciação

// ── Operadores de Atribuição ─────────────────────────────────

let x = 10;
x += 5;   // x = x + 5  → 15
x -= 3;   // x = x - 3  → 12
x *= 2;   // x = x * 2  → 24
x /= 4;   // x = x / 4  → 6
console.log("x final:", x); // 6

// Incremento e decremento
let contador = 0;
contador++;  // contador = contador + 1
contador++;
contador--;  // contador = contador - 1
console.log("Contador:", contador); // 1

// ── Operadores de Comparação ─────────────────────────────────
// Retornam sempre true ou false

console.log(5 == "5");   // true  — igual em VALOR (faz coerção de tipo)
console.log(5 === "5");  // false — igual em VALOR e TIPO (use sempre ===)
console.log(5 !== 3);    // true  — diferente
console.log(10 > 5);     // true
console.log(10 < 5);     // false
console.log(10 >= 10);   // true
console.log(10 <= 9);    // false

// ⚠️ Dica importante: sempre prefira === ao invés de ==
// == pode causar bugs difíceis de encontrar

// ── Operadores Lógicos ───────────────────────────────────────

const logado = true;
const admin = false;

console.log(logado && admin);  // false — AND: ambos precisam ser true
console.log(logado || admin);  // true  — OR: pelo menos um precisa ser true
console.log(!logado);          // false — NOT: inverte o valor

// Exemplo prático
const idade = 20;
const temIngresso = true;

if (idade >= 18 && temIngresso) {
  console.log("Pode entrar!");
} else {
  console.log("Não pode entrar.");
}

// ── Operador Ternário ────────────────────────────────────────
// Forma curta de if/else: condição ? valorSeTrue : valorSeFalse

const nota = 7;
const resultado = nota >= 6 ? "Aprovado" : "Reprovado";
console.log(resultado); // Aprovado

// ── Operador Nullish Coalescing (??) ─────────────────────────
// Retorna o lado direito apenas se o esquerdo for null ou undefined

const nomeUsuario = null;
const nomePadrao = nomeUsuario ?? "Visitante";
console.log(nomePadrao); // Visitante

// ── Exercício ────────────────────────────────────────────────
// Crie uma variável "salario" e calcule o IR (27.5% acima de 4500)
// Use o operador ternário para exibir se paga ou não IR