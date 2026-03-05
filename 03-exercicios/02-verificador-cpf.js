// ============================================================
// Exercício 02 — Validador de CPF
// ============================================================
// Implementa o algoritmo oficial de validação de CPF

function validarCPF(cpf) {
  // Remove pontos e traços
  const cpfLimpo = cpf.replace(/[.-]/g, "");

  // Deve ter 11 dígitos
  if (cpfLimpo.length !== 11) return false;

  // Rejeita CPFs com todos os dígitos iguais (ex: 111.111.111-11)
  if (/^(\d)\1{10}$/.test(cpfLimpo)) return false;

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