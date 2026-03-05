// ============================================================
// 05 — Funções
// ============================================================

// ── Declaração de função ──────────────────────────────────────
// Pode ser chamada antes de ser declarada (hoisting)

function somar(a, b) {
  return a + b;
}

console.log(somar(3, 7)); // 10

// ── Expressão de função ───────────────────────────────────────
// Não tem hoisting — deve ser declarada antes de usar

const multiplicar = function(a, b) {
  return a * b;
};

console.log(multiplicar(4, 5)); // 20

// ── Arrow function ────────────────────────────────────────────
// Forma moderna e compacta

const dividir = (a, b) => a / b;
console.log(dividir(10, 2)); // 5

// Com bloco quando há mais de uma linha
const calcularDesconto = (preco, percentual) => {
  const desconto = preco * (percentual / 100);
  return preco - desconto;
};

console.log(calcularDesconto(100, 20)); // 80

// ── Parâmetros padrão ─────────────────────────────────────────

function saudar(nome, saudacao = "Olá") {
  return `${saudacao}, ${nome}!`;
}

console.log(saudar("Lucas"));            // Olá, Lucas!
console.log(saudar("Ana", "Bem-vinda")); // Bem-vinda, Ana!

// ── Rest parameters ───────────────────────────────────────────
// Recebe quantidade variável de argumentos como array

function somarTodos(...numeros) {
  return numeros.reduce((acc, num) => acc + num, 0);
}

console.log(somarTodos(1, 2, 3));          // 6
console.log(somarTodos(10, 20, 30, 40));   // 100

// ── Funções que retornam funções ──────────────────────────────

function criarMultiplicador(fator) {
  return (numero) => numero * fator;
}

const dobrar = criarMultiplicador(2);
const triplicar = criarMultiplicador(3);

console.log(dobrar(5));    // 10
console.log(triplicar(5)); // 15

// ── Exemplo prático: formatador de moeda ─────────────────────

const formatarMoeda = (valor) => {
  return valor.toLocaleString("pt-BR", {
    style: "currency",
    currency: "BRL"
  });
};

console.log(formatarMoeda(1500));    // R$ 1.500,00
console.log(formatarMoeda(99.90));   // R$ 99,90

// ── Exercício ────────────────────────────────────────────────
// Crie uma função que receba um array de notas
// e retorne a média, o maior valor e o menor valor