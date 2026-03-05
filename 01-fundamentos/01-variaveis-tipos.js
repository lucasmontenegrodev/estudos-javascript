// ============================================================
// 01 — Variáveis e Tipos de Dados
// ============================================================
// JavaScript tem 3 formas de declarar variáveis:
// var   → escopo global/função (evite usar, forma antiga)
// let   → escopo de bloco, valor pode mudar
// const → escopo de bloco, valor não pode ser reatribuído

// ── Declaração de variáveis ──────────────────────────────────

const nome = "Lucas";          // string
let idade = 25;                // number
const ativo = true;            // boolean
let endereco = null;           // null (ausência intencional de valor)
let telefone = undefined;      // undefined (variável declarada sem valor)

console.log("Nome:", nome);
console.log("Idade:", idade);
console.log("Ativo:", ativo);

// ── Tipos de dados ───────────────────────────────────────────

// typeof retorna o tipo de uma variável
console.log(typeof nome);      // "string"
console.log(typeof idade);     // "number"
console.log(typeof ativo);     // "boolean"
console.log(typeof endereco);  // "object" (comportamento histórico do JS)
console.log(typeof telefone);  // "undefined"

// ── String ───────────────────────────────────────────────────

const linguagem = "JavaScript";
console.log(linguagem.length);          // 10 (tamanho da string)
console.log(linguagem.toUpperCase());   // JAVASCRIPT
console.log(linguagem.toLowerCase());   // javascript
console.log(linguagem.includes("Java")); // true

// Template literals — forma moderna de concatenar strings
const mensagem = `Olá, meu nome é ${nome} e tenho ${idade} anos.`;
console.log(mensagem);

// ── Number ───────────────────────────────────────────────────

const preco = 99.90;
const desconto = 10;
const total = preco - (preco * desconto / 100);
console.log("Total com desconto:", total.toFixed(2)); // 89.91

// NaN — Not a Number (resultado de operação inválida)
console.log("abc" * 2);       // NaN
console.log(isNaN("abc"));    // true
console.log(isNaN(42));       // false

// ── Boolean ──────────────────────────────────────────────────

const logado = true;
const admin = false;

// Valores "falsy" em JS (equivalem a false em condicionais):
// false, 0, "", null, undefined, NaN

console.log(Boolean(0));         // false
console.log(Boolean(""));        // false
console.log(Boolean("Lucas"));   // true
console.log(Boolean(1));         // true

// ── Array ────────────────────────────────────────────────────

const frutas = ["maçã", "banana", "laranja"];
console.log(frutas[0]);          // maçã
console.log(frutas.length);      // 3

// ── Object ───────────────────────────────────────────────────

const usuario = {
  nome: "Lucas",
  idade: 25,
  ativo: true
};

console.log(usuario.nome);       // Lucas
console.log(usuario["idade"]);   // 25

// ── Exercício ────────────────────────────────────────────────
// Crie uma variável para cada tipo: string, number, boolean
// e exiba no console usando template literals