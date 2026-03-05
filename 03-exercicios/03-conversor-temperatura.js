// ============================================================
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