// ============================================================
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