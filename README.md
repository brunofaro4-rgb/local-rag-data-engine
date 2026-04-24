# 🧠 Local AI Data Extraction Engine

Um pipeline de extração de dados 100% local, desenhado para processar dezenas de documentos científicos em massa (PDF) e gerar relatórios estruturados (Word), utilizando Large Language Models (LLMs) offline.

## 💼 Valor de Negócio
- **Custo Zero em APIs:** Processamento feito inteiramente em hardware local (GPU RX 9060 XT), eliminando subscrições da OpenAI/Anthropic.
- **Privacidade Absoluta:** Os documentos nunca saem da máquina, ideal para dados médicos, financeiros ou confidenciais (No Cloud).
- **Sanitização de Dados:** Inclui lógica em Python para cruzar informações, eliminar duplicados, corrigir alucinações da IA e forçar formatos (ex: Nomenclatura Binomial).
- **Filtros Avançados:** O motor Python atua como "gatekeeper", avaliando lógicas complexas (ex: "Filtrar apenas animais de Portugal com Índice de Perigo >= 3") antes de gerar o relatório final.

## 🛠️ Stack Tecnológico
- **Python 3.10+**
- **LlamaIndex:** Framework de orquestração RAG e embeddings.
- **LM Studio:** Servidor local para correr o modelo Llama 3.1.
- **PyMuPDF:** Leitura e OCR de PDFs complexos.
- **Python-docx:** Geração e formatação automática de relatórios.

## ⚙️ Arquitetura do Sistema
1. `main.py`: O "Motor". Varre o diretório de inputs, indexa os PDFs e força a extração de um JSON estruturado através do LLM.
2. `gerar_relatorio.py`: O "Relator". Processa os JSONs brutos, higieniza os dados, cruza informação de múltiplos documentos e gera um ficheiro `.docx` limpo e formatado.