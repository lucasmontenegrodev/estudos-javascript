// ============================================================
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