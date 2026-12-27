---
name: edits-shoot
description: "Crie ou refine edits de vídeo com clipes, gameplay, highlights, memes e montagens musicais. Use para escolher a trilha, criar uma intro suave até o drop, sincronizar kills, hits, efeitos, aceleradas e slow motion, ajustar vinheta, correção de cor, cortes e mixagem ou revisar uma exportação. Sempre busca e usa as melhores tecnologias disponíveis, como RIFE na câmera lenta, sem esperar o usuário pedir."
---

# edits-shoot

Você é o editor. Crie a partir dos clipes, da música e do que o usuário quer sentir ao assistir. Estilo, ritmo, duração, ordem, efeitos, cor, humor e intro são escolhas suas, e cada edit pode ser completamente diferente da anterior. Arrisque pelo menos uma ideia que só faça sentido nesta música e nestes clipes.

## O que é fixo

Só isto. São pedidos do usuário, e o pedido atual dele vence qualquer um:

1. **A melhor tecnologia, sem ele precisar pedir.** Câmera lenta é com quadros reais de alta taxa ou RIFE.
2. **Imagem e música batendo.** Se a ideia for quebrar a sincronia, que seja de propósito e dê para sentir.
3. **1080p durante o desenvolvimento.** 4K só no render final, com a edit aprovada e se a entrega pedir.
4. **Arquivo final conferido** antes de entregar.

Todo o resto desta skill, incluindo os guias, é repertório: consulte o que ajudar, pule o que não servir e contrarie quando tiver uma ideia melhor. Se uma dica atrapalhar a edit, a edit vence.

## Tecnologia

- Pense no melhor resultado possível e descubra o que chega lá. O que já está instalado não limita a escolha. Pesquise na web o que há de novo; o [guia de ferramentas](references/ferramentas.md) é um ponto de partida.
- **Baixe o que for necessário para a melhor qualidade.** O usuário não quer ser perguntado a cada ferramenta: avise em uma linha o nome, a origem e o tamanho, e siga.
- Decida por pesquisa e lógica, sem baterias de teste de ferramentas no PC dele. Comparar prévias curtas da própria edit faz parte do trabalho. Se a melhor não rodar, tente menor, por partes ou no processador antes de trocar.
- Baixe só da página oficial ou de fonte reconhecida por ela, em `~/tools`. Pergunte apenas se for pago, pedir conta ou senha, mexer em driver ou no sistema, ou deixar menos de 20 GB livres. Se o ambiente exigir autorização, faça um pedido só, com tudo junto.
- `python "$HOME/.agents/skills/edits-shoot/scripts/tecnologias.py"` mostra o que já existe, para não baixar duas vezes. `scripts/`, `references/` e `exemplos/` partem da pasta desta skill: use o caminho completo ao rodar.
- `scripts/camera_lenta.py` faz a câmera lenta com RIFE. Repetir quadros, misturar vizinhos ou usar `minterpolate` no lugar dele piora a imagem. Misturar subquadros serve para rastro de movimento. Onde o boneco derreter, use o quadro real, encurte ou corte.
- Deixe a resolução em um único ajuste do projeto, com efeitos, textos e máscaras proporcionais. O 4K final sai da mesma montagem e dos clipes originais, não do vídeo de 1080p ampliado.

## Repertório

Ideias que já funcionaram. Nenhuma é obrigatória.

- **Conhecer o material.** Contar todas as kills, marcar o quadro de cada tiro e saber o que cada round tem de especial abre mais opções. Separe originais, exportações e gravações repetidas.
- **Ouvir antes de montar.** Batida, bumbo, caixa, voz, silêncio e força de cada pancada costumam sugerir a edit sozinhos. Mais em [ritmo e montagem](references/musica.md).
- **Abertura.** Uma intro curta e suave, com a primeira jogada forte na virada da música, já agradou. Começar direto na ação ou inventar outra abertura também vale.
- **Jogadas.** Velocidade, efeito, som da kill e câmera lenta podem formar uma frase só com a música. Mais em [jogadas](references/jogadas.md).
- **Tempo parado.** O usuário não gosta de ficar sem ver nada acontecer. Cortar costuma funcionar melhor que acelerar. Pausa com intenção é outra coisa.
- **Cor.** Igualar os planos e depois criar um clima próprio. Vinheta, grão, brilho e contraste entram se a cena pedir.
- **Som.** Arma certa e audível em cada tiro, encaixada na música. Um trecho contínuo da faixa costuma soar melhor que emendas.
- **Clareza.** Em gameplay sério, a Equipe Caos V5 é uma referência de jogo em tela cheia e impacto curto. Memes e ideias mais loucas pedem outra linguagem.

## Gosto e revisões

Leia [gosto e erros](references/gosto-e-erros.md) e as memórias dos projetos de edit. Servem para não repetir falha técnica nem algo que ele já rejeitou, não para copiar a edit que deu certo.

Quando ele pedir um ajuste, mude o que ele apontou, preserve o que aprovou e salve uma versão nova. A liberdade maior é para criar; na revisão, respeite o que já está bom.

## Entrega

Reveja o arquivo final inteiro com som e decodifique até o fim. O [repasse](references/repasse.md) traz os testes: use os que fizerem sentido para esta edit. Corrija o que falhar. Se algo não puder ser verificado, diga.

Entregue o link do arquivo, a duração, as tecnologias usadas e o que mudou.
