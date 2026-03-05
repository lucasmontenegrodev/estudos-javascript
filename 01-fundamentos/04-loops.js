// ============================================================
// 04 — Loops (Laços de Repetição)
// ============================================================

// ── for ──────────────────────────────────────────────────────
// Quando você sabe quantas vezes vai repetir

console.log("--- for ---");
for (let i = 1; i <= 5; i++) {
  console.log(`Iteração ${i}`);
}

// ── while ────────────────────────────────────────────────────
// Quando você não sabe quantas vezes vai repetir

console.log("--- while ---");
let tentativas = 0;
let senhaCorreta = false;

while (!senhaCorreta && tentativas < 3) {
  tentativas++;
  console.log(`Tentativa ${tentativas}`);
  if (tentativas === 3) senhaCorreta = true; // simulando acerto na 3ª tentativa
}
console.log("Tentativas usadas:", tentativas);

// ── do...while ───────────────────────────────────────────────
// Executa pelo menos 1 vez antes de verificar a condição

console.log("--- do while ---");
let numero = 1;
do {
  console.log("Número:", numero);
  numero++;
} while (numero <= 3);

// ── for...of ─────────────────────────────────────────────────
// Itera sobre elementos de um array (forma moderna)

console.log("--- for...of ---");
const linguagens = ["JavaScript", "Python", "Java"];

for (const lang of linguagens) {
  console.log(`Linguagem: ${lang}`);
}

// ── for...in ─────────────────────────────────────────────────
// Itera sobre as chaves de um objeto

console.log("--- for...in ---");
const usuario = { nome: "Lucas", idade: 25, cargo: "QA" };

for (const chave in usuario) {
  console.log(`${chave}: ${usuario[chave]}`);
}

// ── break e continue ─────────────────────────────────────────

console.log("--- break ---");
for (let i = 1; i <= 10; i++) {
  if (i === 5) break; // para o loop quando i chega em 5
  console.log(i);
}
// Saída: 1, 2, 3, 4

console.log("--- continue ---");
for (let i = 1; i <= 5; i++) {
  if (i === 3) continue; // pula o 3 e continua
  console.log(i);
}
// Saída: 1, 2, 4, 5

// ── Exemplo prático: somar números de um array ───────────────

const numeros = [10, 20, 30, 40, 50];
let soma = 0;

for (const num of numeros) {
  soma += num;
}

console.log("Soma total:", soma); // 150

// ── Exercício ────────────────────────────────────────────────
// Use um for para exibir a tabuada do 7 (de 1 a 10)