// ============================================================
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