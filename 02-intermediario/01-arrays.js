// ============================================================
// 01 — Arrays (Intermediário)
// ============================================================

const produtos = [
  { nome: "Tênis", preco: 180, categoria: "calçados" },
  { nome: "Camiseta", preco: 49, categoria: "roupas" },
  { nome: "Calça", preco: 120, categoria: "roupas" },
  { nome: "Mochila", preco: 95, categoria: "acessórios" },
  { nome: "Chinelo", preco: 35, categoria: "calçados" },
];

// ── forEach ───────────────────────────────────────────────────
// Percorre o array sem retornar nada

console.log("--- forEach ---");
produtos.forEach(produto => {
  console.log(`${produto.nome}: R$ ${produto.preco}`);
});

// ── map ───────────────────────────────────────────────────────
// Transforma cada elemento — retorna novo array

console.log("--- map ---");
const nomesEmMaiusculo = produtos.map(p => p.nome.toUpperCase());
console.log(nomesEmMaiusculo);

const precosComDesconto = produtos.map(p => ({
  ...p,
  preco: p.preco * 0.9  // 10% de desconto em tudo
}));
console.log("Com desconto:", precosComDesconto.map(p => `${p.nome}: R$${p.preco.toFixed(2)}`));

// ── filter ────────────────────────────────────────────────────
// Filtra elementos — retorna novo array só com os que passam no teste

console.log("--- filter ---");
const apenasRoupas = produtos.filter(p => p.categoria === "roupas");
console.log("Roupas:", apenasRoupas.map(p => p.nome));

const baratos = produtos.filter(p => p.preco < 100);
console.log("Abaixo de R$100:", baratos.map(p => p.nome));

// ── find ──────────────────────────────────────────────────────
// Retorna o PRIMEIRO elemento que passa no teste

console.log("--- find ---");
const mochila = produtos.find(p => p.nome === "Mochila");
console.log("Encontrado:", mochila);

// ── reduce ────────────────────────────────────────────────────
// Reduz o array a um único valor (soma, objeto, etc.)

console.log("--- reduce ---");
const totalCarrinho = produtos.reduce((acumulador, produto) => {
  return acumulador + produto.preco;
}, 0);

console.log("Total do carrinho: R$", totalCarrinho); // 479

// ── some e every ──────────────────────────────────────────────

const temProdutoBarato = produtos.some(p => p.preco < 40);
console.log("Tem produto abaixo de R$40?", temProdutoBarato); // true

const todosSaoCaros = produtos.every(p => p.preco > 200);
console.log("Todos acima de R$200?", todosSaoCaros); // false

// ── sort ──────────────────────────────────────────────────────

const porPreco = [...produtos].sort((a, b) => a.preco - b.preco);
console.log("Do mais barato ao mais caro:");
porPreco.forEach(p => console.log(`  ${p.nome}: R$${p.preco}`));

// ── Encadeamento de métodos ───────────────────────────────────

const resultadoFinal = produtos
  .filter(p => p.categoria === "roupas")
  .map(p => ({ ...p, preco: p.preco * 0.8 }))
  .sort((a, b) => a.preco - b.preco);

console.log("Roupas com 20% off, ordenadas por preço:", resultadoFinal);

// ── Exercício ────────────────────────────────────────────────
// Use filter + reduce para calcular o total apenas dos
// produtos da categoria "calçados"