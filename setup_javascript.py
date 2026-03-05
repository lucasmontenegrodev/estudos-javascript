import os

README = """# 📚 Estudos em JavaScript — Do Iniciante ao Intermediário

> Repositório de estudos pessoais em JavaScript cobrindo conceitos fundamentais e intermediários com exemplos práticos e exercícios comentados em português.

---

## 📁 Estrutura do Repositório

```
estudos-javascript/
│
├── 01-fundamentos/
│   ├── 01-variaveis-tipos.js
│   ├── 02-operadores.js
│   ├── 03-condicionais.js
│   ├── 04-loops.js
│   └── 05-funcoes.js
│
├── 02-intermediario/
│   ├── 01-arrays.js
│   ├── 02-objetos.js
│   ├── 03-arrow-functions.js
│   ├── 04-destructuring.js
│   └── 05-promises-async-await.js
│
├── 03-exercicios/
│   ├── 01-calculadora.js
│   ├── 02-verificador-cpf.js
│   ├── 03-conversor-temperatura.js
│   ├── 04-lista-tarefas.js
│   └── 05-consumir-api.js
│
└── README.md
```

---

## 📋 Índice de Conteúdos

### 🟢 Fundamentos
| Arquivo | Conceito |
|---|---|
| [01-variaveis-tipos.js](./01-fundamentos/01-variaveis-tipos.js) | var, let, const, tipos de dados |
| [02-operadores.js](./01-fundamentos/02-operadores.js) | Aritméticos, comparação, lógicos |
| [03-condicionais.js](./01-fundamentos/03-condicionais.js) | if/else, switch, operador ternário |
| [04-loops.js](./01-fundamentos/04-loops.js) | for, while, do while, for...of |
| [05-funcoes.js](./01-fundamentos/05-funcoes.js) | Declaração, expressão, parâmetros, retorno |

### 🟡 Intermediário
| Arquivo | Conceito |
|---|---|
| [01-arrays.js](./02-intermediario/01-arrays.js) | map, filter, reduce, find, forEach |
| [02-objetos.js](./02-intermediario/02-objetos.js) | Criação, métodos, this, spread |
| [03-arrow-functions.js](./02-intermediario/03-arrow-functions.js) | Sintaxe, diferenças, uso prático |
| [04-destructuring.js](./02-intermediario/04-destructuring.js) | Arrays, objetos, parâmetros |
| [05-promises-async-await.js](./02-intermediario/05-promises-async-await.js) | Assíncrono, Promise, async/await |

### 🔵 Exercícios Práticos
| Arquivo | Descrição |
|---|---|
| [01-calculadora.js](./03-exercicios/01-calculadora.js) | Calculadora com as 4 operações |
| [02-verificador-cpf.js](./03-exercicios/02-verificador-cpf.js) | Validação de CPF com algoritmo real |
| [03-conversor-temperatura.js](./03-exercicios/03-conversor-temperatura.js) | Celsius, Fahrenheit e Kelvin |
| [04-lista-tarefas.js](./03-exercicios/04-lista-tarefas.js) | CRUD de tarefas com array |
| [05-consumir-api.js](./03-exercicios/05-consumir-api.js) | Fetch + async/await consumindo API pública |

---

## 🚀 Como executar

```bash
# Instale o Node.js em nodejs.org
# Depois rode qualquer arquivo com:
node nome-do-arquivo.js

# Exemplo:
node 01-fundamentos/01-variaveis-tipos.js
```

---

## 🛠️ Tecnologias

![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Node.js](https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white)
"""

F01_VARIAVEIS = """// ============================================================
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
"""

F02_OPERADORES = """// ============================================================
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
"""

F03_CONDICIONAIS = """// ============================================================
// 03 — Condicionais
// ============================================================

// ── if / else if / else ──────────────────────────────────────

const hora = 14;

if (hora < 12) {
  console.log("Bom dia!");
} else if (hora < 18) {
  console.log("Boa tarde!");
} else {
  console.log("Boa noite!");
}

// ── switch ───────────────────────────────────────────────────
// Útil quando se tem muitas condições com valores exatos

const diaSemana = 3;
let nomeDia;

switch (diaSemana) {
  case 1:
    nomeDia = "Segunda-feira";
    break;
  case 2:
    nomeDia = "Terça-feira";
    break;
  case 3:
    nomeDia = "Quarta-feira";
    break;
  case 4:
    nomeDia = "Quinta-feira";
    break;
  case 5:
    nomeDia = "Sexta-feira";
    break;
  case 6:
    nomeDia = "Sábado";
    break;
  case 7:
    nomeDia = "Domingo";
    break;
  default:
    nomeDia = "Dia inválido";
}

console.log(nomeDia); // Quarta-feira

// ── Operador ternário ────────────────────────────────────────

const idade = 17;
const acesso = idade >= 18 ? "Permitido" : "Negado";
console.log("Acesso:", acesso); // Negado

// ── Exemplo prático: sistema de notas ────────────────────────

function classificarNota(nota) {
  if (nota >= 9) return "Excelente";
  else if (nota >= 7) return "Bom";
  else if (nota >= 5) return "Regular";
  else return "Insuficiente";
}

console.log(classificarNota(9.5)); // Excelente
console.log(classificarNota(7.0)); // Bom
console.log(classificarNota(5.5)); // Regular
console.log(classificarNota(3.0)); // Insuficiente

// ── Exemplo prático: validação de login ──────────────────────

function validarLogin(usuario, senha) {
  const usuarioCorreto = "admin";
  const senhaCorreta = "123456";

  if (!usuario || !senha) {
    return "Preencha todos os campos.";
  }

  if (usuario === usuarioCorreto && senha === senhaCorreta) {
    return "Login realizado com sucesso!";
  } else {
    return "Usuário ou senha incorretos.";
  }
}

console.log(validarLogin("admin", "123456")); // Login realizado com sucesso!
console.log(validarLogin("admin", "errado")); // Usuário ou senha incorretos.
console.log(validarLogin("", "123456"));       // Preencha todos os campos.

// ── Exercício ────────────────────────────────────────────────
// Crie uma função que receba a velocidade de um carro e retorne:
// "Normal" (até 60), "Atenção" (61-80), "Multa" (acima de 80)
"""

F04_LOOPS = """// ============================================================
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
"""

F05_FUNCOES = """// ============================================================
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
"""

I01_ARRAYS = """// ============================================================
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
"""

I02_OBJETOS = """// ============================================================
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
"""

I03_ARROW = """// ============================================================
// 03 — Arrow Functions
// ============================================================

// ── Sintaxe básica ────────────────────────────────────────────

// Função tradicional
function somar(a, b) {
  return a + b;
}

// Arrow function equivalente
const somarArrow = (a, b) => a + b;

console.log(somar(3, 4));       // 7
console.log(somarArrow(3, 4));  // 7

// ── Variações de sintaxe ──────────────────────────────────────

// 1 parâmetro — parênteses opcionais
const dobrar = n => n * 2;
console.log(dobrar(5)); // 10

// Sem parâmetros — parênteses obrigatórios
const saudar = () => "Olá, mundo!";
console.log(saudar());

// Com bloco — precisa de return explícito
const calcularIMC = (peso, altura) => {
  const imc = peso / (altura * altura);
  return imc.toFixed(2);
};
console.log(calcularIMC(70, 1.75)); // 22.86

// Retornando objeto — envolva em parênteses
const criarUsuario = (nome, email) => ({ nome, email, ativo: true });
console.log(criarUsuario("Lucas", "lucas@email.com"));

// ── Arrow functions com arrays ────────────────────────────────

const numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10];

const pares = numeros.filter(n => n % 2 === 0);
console.log("Pares:", pares); // [2, 4, 6, 8, 10]

const quadrados = numeros.map(n => n ** 2);
console.log("Quadrados:", quadrados);

const soma = numeros.reduce((acc, n) => acc + n, 0);
console.log("Soma:", soma); // 55

// ── Diferença importante: this ────────────────────────────────
// Arrow functions NÃO têm seu próprio "this"
// Elas herdam o "this" do contexto onde foram criadas

const timer = {
  segundos: 0,

  iniciar() {
    // Arrow function herda o "this" do método iniciar
    const intervalo = setInterval(() => {
      this.segundos++;
      console.log(`Segundos: ${this.segundos}`);
      if (this.segundos >= 3) clearInterval(intervalo);
    }, 1000);
  }
};

// timer.iniciar(); // descomente para testar

// ── Exercício ────────────────────────────────────────────────
// Reescreva as funções abaixo como arrow functions:
// function quadrado(n) { return n * n; }
// function ePositivo(n) { return n > 0; }
// function saudacao(nome) { return "Olá " + nome; }
"""

I04_DESTRUCTURING = """// ============================================================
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
"""

I05_ASYNC = """// ============================================================
// 05 — Promises e Async/Await
// ============================================================

// ── O problema: código assíncrono ────────────────────────────
// JS executa de forma não-bloqueante — operações demoradas
// (chamadas de API, leitura de arquivo) não travam o código

// ── Promise ───────────────────────────────────────────────────
// Representa um valor que pode estar disponível agora,
// no futuro, ou nunca. Tem 3 estados: pending, fulfilled, rejected

function buscarUsuario(id) {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      if (id > 0) {
        resolve({ id, nome: "Lucas", email: "lucas@email.com" });
      } else {
        reject(new Error("ID inválido"));
      }
    }, 1000); // simula 1 segundo de delay
  });
}

// Consumindo com .then() e .catch()
buscarUsuario(1)
  .then(usuario => console.log("Usuário:", usuario))
  .catch(erro => console.error("Erro:", erro.message))
  .finally(() => console.log("Requisição finalizada"));

// ── Async/Await ───────────────────────────────────────────────
// Forma moderna de trabalhar com Promises
// async → marca a função como assíncrona
// await → pausa a execução até a Promise resolver

async function carregarUsuario(id) {
  try {
    console.log("Buscando usuário...");
    const usuario = await buscarUsuario(id);
    console.log("Usuário carregado:", usuario.nome);
    return usuario;
  } catch (erro) {
    console.error("Falha ao carregar:", erro.message);
  }
}

carregarUsuario(1);
carregarUsuario(-1); // vai cair no catch

// ── Promise.all ───────────────────────────────────────────────
// Executa múltiplas Promises em paralelo
// Resolve quando TODAS terminam, rejeita se UMA falhar

async function carregarDados() {
  try {
    const [usuario, produtos] = await Promise.all([
      buscarUsuario(1),
      Promise.resolve(["Tênis", "Camiseta", "Calça"]) // simulando outra chamada
    ]);
    console.log("Dados carregados em paralelo:");
    console.log("Usuário:", usuario.nome);
    console.log("Produtos:", produtos);
  } catch (erro) {
    console.error("Erro:", erro.message);
  }
}

carregarDados();

// ── Consumindo API real com fetch ────────────────────────────
// fetch é nativo do browser e do Node.js 18+

async function buscarPostsAPI() {
  try {
    const resposta = await fetch("https://jsonplaceholder.typicode.com/posts?_limit=3");

    if (!resposta.ok) {
      throw new Error(`Erro HTTP: ${resposta.status}`);
    }

    const posts = await resposta.json();

    posts.forEach(post => {
      console.log(`[${post.id}] ${post.title}`);
    });

  } catch (erro) {
    console.error("Falha na API:", erro.message);
  }
}

buscarPostsAPI();

// ── Exercício ────────────────────────────────────────────────
// Crie uma função async que consome a API pública:
// https://viacep.com.br/ws/50000000/json/
// e exibe o logradouro, bairro e cidade do CEP retornado
"""

EX01_CALC = """// ============================================================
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
"""

EX02_CPF = """// ============================================================
// Exercício 02 — Validador de CPF
// ============================================================
// Implementa o algoritmo oficial de validação de CPF

function validarCPF(cpf) {
  // Remove pontos e traços
  const cpfLimpo = cpf.replace(/[.-]/g, "");

  // Deve ter 11 dígitos
  if (cpfLimpo.length !== 11) return false;

  // Rejeita CPFs com todos os dígitos iguais (ex: 111.111.111-11)
  if (/^(\\d)\\1{10}$/.test(cpfLimpo)) return false;

  // Validação do 1º dígito verificador
  let soma = 0;
  for (let i = 0; i < 9; i++) {
    soma += parseInt(cpfLimpo[i]) * (10 - i);
  }
  let digito1 = (soma * 10) % 11;
  if (digito1 === 10 || digito1 === 11) digito1 = 0;
  if (digito1 !== parseInt(cpfLimpo[9])) return false;

  // Validação do 2º dígito verificador
  soma = 0;
  for (let i = 0; i < 10; i++) {
    soma += parseInt(cpfLimpo[i]) * (11 - i);
  }
  let digito2 = (soma * 10) % 11;
  if (digito2 === 10 || digito2 === 11) digito2 = 0;
  if (digito2 !== parseInt(cpfLimpo[10])) return false;

  return true;
}

// Testes
console.log(validarCPF("529.982.247-25")); // true  — CPF válido
console.log(validarCPF("111.111.111-11")); // false — dígitos repetidos
console.log(validarCPF("123.456.789-00")); // false — inválido
console.log(validarCPF("000.000.000-00")); // false — dígitos repetidos
"""

EX03_TEMP = """// ============================================================
// Exercício 03 — Conversor de Temperatura
// ============================================================

const conversor = {
  celsiusParaFahrenheit: (c) => (c * 9/5) + 32,
  celsiusParaKelvin: (c) => c + 273.15,
  fahrenheitParaCelsius: (f) => (f - 32) * 5/9,
  fahrenheitParaKelvin: (f) => (f - 32) * 5/9 + 273.15,
  kelvinParaCelsius: (k) => k - 273.15,
  kelvinParaFahrenheit: (k) => (k - 273.15) * 9/5 + 32,
};

function converterTemperatura(valor, de, para) {
  const chave = `${de.toLowerCase()}Para${para.charAt(0).toUpperCase() + para.slice(1).toLowerCase()}`;
  
  if (!conversor[chave]) {
    throw new Error(`Conversão de ${de} para ${para} não suportada`);
  }
  
  return conversor[chave](valor).toFixed(2);
}

// Testes
console.log(`0°C  = ${converterTemperatura(0, "celsius", "fahrenheit")}°F`);     // 32.00
console.log(`100°C = ${converterTemperatura(100, "celsius", "fahrenheit")}°F`);  // 212.00
console.log(`0°C  = ${converterTemperatura(0, "celsius", "kelvin")}K`);          // 273.15
console.log(`98.6°F = ${converterTemperatura(98.6, "fahrenheit", "celsius")}°C`);// 37.00
console.log(`300K = ${converterTemperatura(300, "kelvin", "celsius")}°C`);       // 26.85
"""

EX04_TAREFAS = """// ============================================================
// Exercício 04 — Lista de Tarefas (CRUD)
// ============================================================

const listaTarefas = {
  tarefas: [],
  proximoId: 1,

  adicionar(titulo, prioridade = "normal") {
    const tarefa = {
      id: this.proximoId++,
      titulo,
      prioridade,
      concluida: false,
      criadaEm: new Date().toLocaleDateString("pt-BR")
    };
    this.tarefas.push(tarefa);
    console.log(`✅ Tarefa "${titulo}" adicionada (ID: ${tarefa.id})`);
    return tarefa;
  },

  concluir(id) {
    const tarefa = this.tarefas.find(t => t.id === id);
    if (!tarefa) return console.log(`❌ Tarefa ${id} não encontrada`);
    tarefa.concluida = true;
    console.log(`🎉 Tarefa "${tarefa.titulo}" concluída!`);
  },

  remover(id) {
    const index = this.tarefas.findIndex(t => t.id === id);
    if (index === -1) return console.log(`❌ Tarefa ${id} não encontrada`);
    const [removida] = this.tarefas.splice(index, 1);
    console.log(`🗑️  Tarefa "${removida.titulo}" removida`);
  },

  listar(filtro = "todas") {
    let resultado = this.tarefas;
    if (filtro === "pendentes") resultado = this.tarefas.filter(t => !t.concluida);
    if (filtro === "concluidas") resultado = this.tarefas.filter(t => t.concluida);

    console.log(`\\n📋 Tarefas (${filtro}):`);
    if (resultado.length === 0) return console.log("  Nenhuma tarefa encontrada.");

    resultado.forEach(t => {
      const status = t.concluida ? "✅" : "⏳";
      console.log(`  ${status} [${t.id}] ${t.titulo} (${t.prioridade})`);
    });
  },

  resumo() {
    const total = this.tarefas.length;
    const concluidas = this.tarefas.filter(t => t.concluida).length;
    console.log(`\\n📊 Resumo: ${concluidas}/${total} concluídas`);
  }
};

// Uso
listaTarefas.adicionar("Estudar JavaScript", "alta");
listaTarefas.adicionar("Fazer exercícios de Cypress", "alta");
listaTarefas.adicionar("Atualizar portfólio no GitHub", "normal");
listaTarefas.adicionar("Revisar test cases", "normal");

listaTarefas.concluir(1);
listaTarefas.concluir(3);

listaTarefas.listar("todas");
listaTarefas.listar("pendentes");
listaTarefas.listar("concluidas");
listaTarefas.resumo();

listaTarefas.remover(2);
listaTarefas.listar("todas");
"""

EX05_API = """// ============================================================
// Exercício 05 — Consumir API pública com fetch
// ============================================================
// API usada: JSONPlaceholder (https://jsonplaceholder.typicode.com)
// É uma API REST gratuita para testes e prototipagem

// ── Buscar lista de usuários ──────────────────────────────────

async function listarUsuarios() {
  console.log("\\n👥 Buscando usuários...");

  const resposta = await fetch("https://jsonplaceholder.typicode.com/users");
  const usuarios = await resposta.json();

  usuarios.forEach(u => {
    console.log(`[${u.id}] ${u.name} — ${u.email} — ${u.address.city}`);
  });
}

// ── Buscar posts de um usuário específico ─────────────────────

async function postsPorUsuario(userId) {
  console.log(`\\n📝 Posts do usuário ${userId}:`);

  const resposta = await fetch(
    `https://jsonplaceholder.typicode.com/posts?userId=${userId}`
  );
  const posts = await resposta.json();

  posts.slice(0, 3).forEach(p => {
    console.log(`  [${p.id}] ${p.title}`);
  });
}

// ── Criar um novo post (POST request) ─────────────────────────

async function criarPost(titulo, corpo, userId) {
  console.log("\\n🆕 Criando novo post...");

  const resposta = await fetch("https://jsonplaceholder.typicode.com/posts", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title: titulo, body: corpo, userId })
  });

  const novoPost = await resposta.json();
  console.log("Post criado:", novoPost);
  console.log("Status:", resposta.status); // 201 Created
}

// ── Tratamento de erros ───────────────────────────────────────

async function buscarComTratamento(url) {
  try {
    const resposta = await fetch(url);

    if (!resposta.ok) {
      throw new Error(`Erro ${resposta.status}: ${resposta.statusText}`);
    }

    const dados = await resposta.json();
    return dados;
  } catch (erro) {
    if (erro.name === "TypeError") {
      console.error("Erro de rede — verifique sua conexão");
    } else {
      console.error("Erro na API:", erro.message);
    }
    return null;
  }
}

// ── Executar tudo ─────────────────────────────────────────────

async function main() {
  await listarUsuarios();
  await postsPorUsuario(1);
  await criarPost("Meu primeiro post JS", "Conteúdo do post", 1);
  await buscarComTratamento("https://jsonplaceholder.typicode.com/posts/9999"); // não existe
}

main();
"""

EVIDENCIAS = """# 📁 Evidências de Execução

Coloque aqui screenshots do terminal mostrando os exercícios rodando.

## Como capturar

1. Abra o terminal no VSCode
2. Rode: `node nome-do-arquivo.js`
3. Tire print do resultado
4. Salve nesta pasta com o nome do exercício

## Estrutura sugerida

```
evidencias/
├── 01-variaveis-output.png
├── 02-operadores-output.png
└── ...
```
"""

arquivos = {
    "README.md":                                    README,
    "01-fundamentos/01-variaveis-tipos.js":         F01_VARIAVEIS,
    "01-fundamentos/02-operadores.js":              F02_OPERADORES,
    "01-fundamentos/03-condicionais.js":            F03_CONDICIONAIS,
    "01-fundamentos/04-loops.js":                   F04_LOOPS,
    "01-fundamentos/05-funcoes.js":                 F05_FUNCOES,
    "02-intermediario/01-arrays.js":                I01_ARRAYS,
    "02-intermediario/02-objetos.js":               I02_OBJETOS,
    "02-intermediario/03-arrow-functions.js":       I03_ARROW,
    "02-intermediario/04-destructuring.js":         I04_DESTRUCTURING,
    "02-intermediario/05-promises-async-await.js":  I05_ASYNC,
    "03-exercicios/01-calculadora.js":              EX01_CALC,
    "03-exercicios/02-verificador-cpf.js":          EX02_CPF,
    "03-exercicios/03-conversor-temperatura.js":    EX03_TEMP,
    "03-exercicios/04-lista-tarefas.js":            EX04_TAREFAS,
    "03-exercicios/05-consumir-api.js":             EX05_API,
    "evidencias/README.md":                         EVIDENCIAS,
}

print("\n🚀 Criando repositório de estudos JavaScript...\n")

for caminho, conteudo in arquivos.items():
    pasta = os.path.dirname(caminho)
    if pasta:
        os.makedirs(pasta, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo.strip())
    print(f"  ✅ {caminho}")

print("\n✨ Pronto! 16 arquivos criados com sucesso.")
print("\nPróximos passos:\n")
print("  1. Crie o repositório 'estudos-javascript' no GitHub")
print("  2. git clone https://github.com/lucasmontenegrodev/estudos-javascript.git")
print("  3. cd estudos-javascript")
print("  4. Coloque este script aqui e rode: python setup_javascript.py")
print("  5. git add .")
print('  6. git commit -m "feat: estrutura completa de estudos JavaScript"')
print("  7. git push origin main --force\n")
