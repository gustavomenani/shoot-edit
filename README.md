# edits-shoot

Skill para agentes de IA editarem vídeos de gameplay e highlights no ritmo da música. Funciona no Claude Code e em outros agentes que leem `SKILL.md`.

A criação é livre. O que ela exige é sincronia de verdade e a busca pela melhor tecnologia em cada etapa: RIFE na câmera lenta, separação de bumbo e caixa para marcar as kills, cor por plano e conferência do arquivo final.

## Escolha a versão

| Versão | O que é | Para quem |
|---|---|---|
| **Completa** | A pasta toda, com guias e scripts. A IA pesquisa, baixa ferramentas como o RIFE e edita. | Quem usa um agente com acesso ao PC |
| **Só instruções** | Um único arquivo, [`edits-shoot-puro.md`](edits-shoot-puro.md). Não baixa nem instala nada. | Quem quer colar em qualquer IA ou usar as ferramentas que já tem |

Para usar a versão só de instruções, baixe o arquivo e anexe ou cole na conversa. Para usá-la como skill, salve como `SKILL.md` em uma pasta chamada `edits-shoot-puro` dentro da pasta de skills do seu agente.

## Instalar a versão completa

No PowerShell:

```powershell
git clone https://github.com/gustavomenani/shoot-edit.git "$HOME\.agents\skills\edits-shoot"
```

Para o Claude Code enxergar a skill:

```powershell
New-Item -ItemType Junction -Path "$HOME\.claude\skills\edits-shoot" -Target "$HOME\.agents\skills\edits-shoot"
```

Se a pasta `.claude\skills` não existir, crie antes. Abra uma sessão nova na pasta dos clipes e chame `/edits-shoot` com a música e o que você quer.

## A versão completa precisa de

- Python 3.12 com `numpy`, `av` e `pillow`.
- [FFmpeg](https://ffmpeg.org/download.html) no PATH ou na pasta indicada em `FFMPEG_DIR`.
- [RIFE para Vulkan](https://github.com/TNTwise/rife-ncnn-vulkan/releases) em `$HOME\tools\rife-tntwise` ou na pasta indicada em `RIFE_DIR`.

O resto a IA baixa quando a edit precisar.

## O que tem aqui

| Caminho | Conteúdo |
|---|---|
| `edits-shoot-puro.md` | Versão só de instruções, em um arquivo |
| `SKILL.md` | O pouco que é fixo e o repertório para criar |
| `references/ferramentas.md` | Melhores tecnologias de cada etapa |
| `references/musica.md` | Ritmo, acentos e montagem |
| `references/jogadas.md` | Como dirigir uma sequência de gameplay |
| `references/repasse.md` | Conferência antes de entregar |
| `scripts/tecnologias.py` | Mostra o que o PC já tem |
| `scripts/camera_lenta.py` | Câmera lenta com RIFE |

A skill não traz o gosto de ninguém. Diga na conversa o que você quer, mande referências e peça ajustes: é daí que a IA tira o estilo.
