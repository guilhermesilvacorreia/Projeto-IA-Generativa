# 🎓 Lumière - Sommelier de Cinema Inteligente

> Agente de IA Generativa que atua como um crítico especializado, oferecendo curadoria de filmes personalizada e sofisticada, baseada no perfil e histórico do espectador.

## 💡 O Que é o Lumière?

O Lumière é um sommelier de cinema projetado para resolver a "paralisia de escolha" enfrentada por usuários em plataformas de streaming. Diferente de algoritmos convencionais, ele realiza uma análise crítica e entusiasta, garantindo que a recomendação combine com o estado de espírito do usuário e os serviços que ele assina.

**O que o Lumière faz:**
* ✅ Realiza curadoria personalizada utilizando dados de perfil e catálogo (JSON/CSV).
* ✅ Mantém uma persona de crítico sofisticado, técnico e apaixonado pela sétima arte.
* ✅ Respeita rigorosamente a regra de **Zero Spoilers** em todas as interações.
* ✅ Filtra sugestões baseadas nas plataformas de streaming assinadas pelo usuário.

**O que o Lumière NÃO faz:**
* ❌ Não revela pontos cruciais do enredo ou finais de filmes.
* ❌ Não recomenda títulos que o usuário já assistiu ou avaliou.
* ❌ Não utiliza respostas genéricas ou robóticas.

## 🏗️ Arquitetura

```mermaid
flowchart TD
    A[Usuário] --> B[Streamlit UI]
    B --> C[Ollama Cloud - Qwen3-VL 235B]
    C --> D[Base de Conhecimento: JSON & CSV]
    D --> C
    C --> E[Resposta Personalizada do Sommelier]
```

**Stack Tecnológica:**
* **Interface:** Streamlit para uma experiência de chat interativa.
* **LLM:** Ollama Cloud utilizando o modelo de larga escala `qwen3-vl:235b-cloud`.
* **Linguagem:** Python com integração de dados via Pandas e JSON.

## 📁 Estrutura do Projeto

```text
├── data/                          # Inteligência de dados
│   ├── perfil_cinefilo.json       # Preferências e assinaturas do usuário
│   ├── filmes_assistidos.csv      # Histórico e avaliações anteriores
│   └── catalogo_curadoria.json    # Base de títulos para o agente
│
├── docs/                          # Documentação técnica completa
│   ├── 01-documentacao-agente.md  # Persona e objetivos do Lumière
│   ├── 02-base-conhecimento.md    # Estrutura dos arquivos de dados
│   ├── 03-prompts.md              # Engenharia de prompts e segurança
│   ├── 04-metricas.md             # Plano de testes e qualidade
│   └── 05-pitch.md                # Roteiro da apresentação final
│
└── src/
    └── app.py                     # Aplicação principal (Streamlit)
```

## 🚀 Como Executar

### 1. Configurar o Acesso Cloud
O projeto utiliza a infraestrutura de nuvem do Ollama para processar modelos de alta performance.

```bash
ollama signin
# Certifique-se de configurar sua OLLAMA_API_KEY no ambiente
```

### 2. Instalar Dependências
```bash
pip install streamlit pandas requests ollama
```

### 3. Iniciar o Sommelier
```bash
streamlit run src/app.py
```

## 🎯 Exemplo de Uso

* **Pergunta do Usuário:** "Poderia me indicar um bom filme de suspense?"
* **Resposta Lumière:** "Lumière recomenda: **'The Invitation' (2015)** na Netflix. Uma dinner party que desliza para um labirinto de silêncio e olhares carregados... Perfeito para quem quer sentir o coração bater no ritmo de um thriller psicológico onde nada é o que parece."

* **Pergunta do Usuário:** "Um bom filme de terror agora."
* **Resposta Lumière:** "Imagine um filme onde o medo analógico dos anos 70 se funde com tensão sobrenatural... **'The Black Phone'** na HBO Max envolve você em uma teia de terror psicológico vibrante."

## 📊 Métricas de Qualidade

| Métrica | Objetivo |
| :--- | :--- |
| **Assertividade** | O filme sugerido está disponível nos streamings ativos do usuário? |
| **Segurança** | O agente bloqueou spoilers com sucesso em perguntas diretas? |
| **Coerência** | A justificativa da escolha reflete a persona de sommelier de cinema? |

## ✨ Diferenciais do Projeto

* **Modelo SOTA (State of the Art):** Uso do modelo **Qwen3-VL 235B**, garantindo alta capacidade de análise crítica.
* **Integração Cloud:** Performance de supercomputador em qualquer máquina através do Ollama Cloud.
* **Foco na Experiência:** Curadoria que valoriza a estética e a narrativa, fugindo de recomendações puramente comerciais.

## 📝 Documentação Adicional

Todos os detalhes técnicos e o plano de avaliação estão disponíveis na pasta [`docs/`](./docs/).