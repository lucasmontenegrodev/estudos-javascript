// ============================================================
// 02 — Objetos (Intermediário)
// ============================================================

// ── Criação de objetos ────────────────────────────────────────

const usuario = {
  nome: "Lucas",
  idade: 25,
  email: "lucas@email.com",
  endereco: {
    cidade: "Recife",
    estado: "PE"
  }
};

// Acesso a propriedades
console.log(usuario.nome);               // Lucas
console.log(usuario["email"]);           // lucas@email.com
console.log(usuario.endereco.cidade);    // Recife

// ── Métodos em objetos ────────────────────────────────────────

const calculadora = {
  historico: [],

  somar(a, b) {
    const resultado = a + b;
    this.historico.push(`${a} + ${b} = ${resultado}`);
    return resultado;
  },

  subtrair(a, b) {
    const resultado = a - b;
    this.historico.push(`${a} - ${b} = ${resultado}`);
    return resultado;
  },

  exibirHistorico() {
    console.log("Histórico:", this.historico);
  }
};

console.log(calculadora.somar(10, 5));      // 15
console.log(calculadora.subtrair(20, 8));   // 12
calculadora.exibirHistorico();

// ── Spread operator ───────────────────────────────────────────

const base = { nome: "Produto", preco: 100 };
const atualizado = { ...base, preco: 80, desconto: true };

console.log(atualizado); // { nome: 'Produto', preco: 80, desconto: true }

// ── Object.keys, values, entries ──────────────────────────────

const config = { tema: "escuro", idioma: "pt-BR", notificacoes: true };

console.log(Object.keys(config));    // ['tema', 'idioma', 'notificacoes']
console.log(Object.values(config));  // ['escuro', 'pt-BR', true]
console.log(Object.entries(config)); // [['tema','escuro'], ...]

// Iterar sobre as entradas
Object.entries(config).forEach(([chave, valor]) => {
  console.log(`${chave} → ${valor}`);
});

// ── Desestruturação de objetos ────────────────────────────────

const { nome, idade, email } = usuario;
console.log(nome, idade, email);

// Com renomeação
const { nome: nomeCompleto, endereco: { cidade } } = usuario;
console.log(nomeCompleto, cidade);

// ── Exercício ────────────────────────────────────────────────
// Crie um objeto "produto" com nome, preco e estoque
// Adicione um método "aplicarDesconto(percentual)"
// que atualiza o preco e retorna o novo valor