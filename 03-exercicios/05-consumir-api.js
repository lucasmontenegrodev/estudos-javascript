// ============================================================
// Exercício 05 — Consumir API pública com fetch
// ============================================================
// API usada: JSONPlaceholder (https://jsonplaceholder.typicode.com)
// É uma API REST gratuita para testes e prototipagem

// ── Buscar lista de usuários ──────────────────────────────────

async function listarUsuarios() {
  console.log("\n👥 Buscando usuários...");

  const resposta = await fetch("https://jsonplaceholder.typicode.com/users");
  const usuarios = await resposta.json();

  usuarios.forEach(u => {
    console.log(`[${u.id}] ${u.name} — ${u.email} — ${u.address.city}`);
  });
}

// ── Buscar posts de um usuário específico ─────────────────────

async function postsPorUsuario(userId) {
  console.log(`\n📝 Posts do usuário ${userId}:`);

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
  console.log("\n🆕 Criando novo post...");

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