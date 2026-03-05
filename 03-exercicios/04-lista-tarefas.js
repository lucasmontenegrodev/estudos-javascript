// ============================================================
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

    console.log(`\n📋 Tarefas (${filtro}):`);
    if (resultado.length === 0) return console.log("  Nenhuma tarefa encontrada.");

    resultado.forEach(t => {
      const status = t.concluida ? "✅" : "⏳";
      console.log(`  ${status} [${t.id}] ${t.titulo} (${t.prioridade})`);
    });
  },

  resumo() {
    const total = this.tarefas.length;
    const concluidas = this.tarefas.filter(t => t.concluida).length;
    console.log(`\n📊 Resumo: ${concluidas}/${total} concluídas`);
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