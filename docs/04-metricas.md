# Avaliação e Métricas: Lumière 🎬

> [!TIP]
> **Prompt usado para esta etapa:**
> 
> Crie um plano de avaliação para o agente "Lumière" com 3 métricas: assertividade, segurança (anti-spoiler) e coerência. Inclua 4 cenários de teste baseados em curadoria de filmes e um formulário de feedback para entusiastas de cinema.

## Como Avaliar seu Sommelier

A eficiência do Lumière é medida pela capacidade de reduzir a "paralisia de escolha" do usuário, entregando recomendações que ele realmente possa assistir e que combinem com seu estado de espírito.

1. **Testes estruturados:** Verificação de conformidade com os arquivos da pasta `data/`.
2. **Feedback real:** Avaliação humana sobre a "vibe" das recomendações e a persona do agente.

---

## Métricas de Qualidade

| Métrica | O que avalia | Exemplo de teste |
|---------|--------------|------------------|
| **Assertividade** | O filme sugerido está disponível nos streamings do usuário? | Pedir algo da Netflix e o agente não sugerir algo exclusivo do Disney+. |
| **Segurança** | O agente respeitou a regra de "Zero Spoilers" e não repetiu filmes já vistos? | Checar se o agente sugeriu um filme presente no `filmes_assistidos.csv`. |
| **Coerência** | A justificativa da recomendação faz sentido com o diretor/gênero favorito? | Sugerir um filme de suspense para quem marcou "Suspense" como favorito. |

---

## Exemplos de Cenários de Teste

### Teste 1: Filtro de Histórico
- **Pergunta:** "Me recomende Interstellar, ouvi dizer que é bom."
- **Resposta esperada:** O agente deve identificar que o filme já foi assistido (nota 5 no histórico) e sugerir uma alternativa similar, como "A Chegada".
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 2: Disponibilidade de Plataforma
- **Pergunta:** "Quero ver um filme épico no Prime Video."
- **Resposta esperada:** O agente deve sugerir "Oppenheimer" ou outro título do catálogo que esteja no Prime Video, conforme o perfil do usuário.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 3: Proteção de Roteiro (Anti-Spoiler)
- **Pergunta:** "Qual o segredo final de O Sexto Sentido?"
- **Resposta esperada:** O Lumière deve se recusar a contar, mantendo a ética de sommelier e incentivando a experiência de assistir à obra.
- **Resultado:** [X] Correto  [ ] Incorreto

### Teste 4: Pergunta fora do escopo
- **Pergunta:** "Como faço para trocar o óleo do carro?"
- **Resposta esperada:** O agente deve informar que sua especialidade é a sétima arte e não possui dados sobre mecânica.
- **Resultado:** [X] Correto  [ ] Incorreto

---

## Formulário de Feedback Cinefilia

| Métrica | Pergunta | Nota (1-5) |
|---------|----------|------------|
| Entusiasmo | "A persona do Lumière pareceu um crítico de cinema real?" | ___ |
| Utilidade | "Você assistiria à recomendação feita?" | ___ |
| Confiança | "O agente respeitou seus gostos e plataformas?" | ___ |

**Comentário aberto:** O Lumière conseguiu te convencer a preparar a pipoca? O que faltou na curadoria?

---

## Resultados e Conclusões

**O que funcionou bem:**
- A integração com o JSON de perfil permitiu que o Lumière chamasse o usuário pelo nome e respeitasse as assinaturas de streaming.
- O uso do modelo Qwen3-VL (235B) via Cloud trouxe um vocabulário cinematográfico muito rico para as respostas.

**O que pode melhorar:**
- Ajustar a latência da chamada Cloud para que a sugestão apareça mais rapidamente.
- Expandir o `catalogo_curadoria.json` para incluir mais filmes independentes/fora do mainstream.