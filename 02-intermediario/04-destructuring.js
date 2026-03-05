// ============================================================
// 04 — Destructuring (Desestruturação)
// ============================================================

// ── Desestruturação de arrays ─────────────────────────────────

const cores = ["vermelho", "verde", "azul", "amarelo"];

// Sem destructuring
const cor1 = cores[0];
const cor2 = cores[1];

// Com destructuring
const [primeira, segunda, , quarta] = cores; // pula a terceira com vírgula
console.log(primeira, segunda, quarta); // vermelho verde amarelo

// Trocar valores de variáveis sem variável auxiliar
let x = 1, y = 2;
[x, y] = [y, x];
console.log(x, y); // 2 1

// Rest em arrays
const [head, ...tail] = [10, 20, 30, 40, 50];
console.log("head:", head);  // 10
console.log("tail:", tail);  // [20, 30, 40, 50]

// ── Desestruturação de objetos ────────────────────────────────

const produto = {
  id: 1,
  nome: "Tênis Runner",
  preco: 180,
  categoria: "calçados",
  estoque: 15
};

// Extraindo propriedades
const { nome, preco, estoque } = produto;
console.log(nome, preco, estoque); // Tênis Runner 180 15

// Renomeando ao desestruturar
const { nome: nomeProduto, preco: valorProduto } = produto;
console.log(nomeProduto, valorProduto);

// Valor padrão se propriedade não existir
const { desconto = 0, nome: n } = produto;
console.log(n, "desconto:", desconto); // Tênis Runner desconto: 0

// Rest em objetos
const { id, nome: nomeProd, ...resto } = produto;
console.log("Resto:", resto); // { preco, categoria, estoque }

// ── Desestruturação em parâmetros de função ───────────────────

// Sem destructuring
function exibirProduto1(produto) {
  console.log(`${produto.nome} — R$${produto.preco}`);
}

// Com destructuring no parâmetro
function exibirProduto2({ nome, preco, categoria = "geral" }) {
  console.log(`${nome} (${categoria}) — R$${preco}`);
}

exibirProduto2(produto);

// ── Desestruturação em loops ──────────────────────────────────

const carrinho = [
  { nome: "Tênis", preco: 180 },
  { nome: "Meia", preco: 20 },
  { nome: "Bermuda", preco: 75 }
];

let total = 0;
for (const { nome, preco } of carrinho) {
  console.log(`${nome}: R$${preco}`);
  total += preco;
}
console.log("Total:", total);

// ── Desestruturação de retorno de função ─────────────────────

function calcularEstatisticas(numeros) {
  const soma = numeros.reduce((a, b) => a + b, 0);
  const media = soma / numeros.length;
  const max = Math.max(...numeros);
  const min = Math.min(...numeros);
  return { soma, media, max, min };
}

const { soma, media, max, min } = calcularEstatisticas([4, 8, 2, 6, 10]);
console.log(`Soma: ${soma} | Média: ${media} | Max: ${max} | Min: ${min}`);

// ── Exercício ────────────────────────────────────────────────
// Dado o objeto abaixo, use destructuring para extrair:
// - nome do usuário renomeado para "nomeCompleto"
// - cidade do endereço
// - o restante das propriedades em uma variável "resto"
// const pessoa = { nome: "Ana", idade: 30, endereco: { cidade: "SP" }, cargo: "Dev" }